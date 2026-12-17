#!/usr/bin/env python3
"""Checks for the forms service. No mail is sent.

    python3 server/test_forms.py
"""
import http.client
import json
import os
import re
import sqlite3
import sys
import tempfile
import threading
import unittest
import uuid
from contextlib import closing

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bw_forms  # noqa: E402

ORIGIN = "https://www.booksworldwide.net"
PDF = b"%PDF-1.4\n1 0 obj<</Type/Catalog>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n"


def multipart(fields, files=None):
    boundary = "----check" + uuid.uuid4().hex
    parts = []
    for name, value in fields.items():
        parts.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (boundary, name, value)).encode("utf-8"))
    for name, (file_name, kind, data) in (files or {}).items():
        parts.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"%s\"\r\nContent-Type: %s\r\n\r\n" % (boundary, name, file_name, kind)).encode("utf-8") + data + b"\r\n")
    parts.append(("--%s--\r\n" % boundary).encode("utf-8"))
    return b"".join(parts), "multipart/form-data; boundary=%s" % boundary


class FormsService(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        os.environ.update({"DATA_DIR": cls.folder.name, "FORMS_PORT": "0", "SMTP_PASS": "", "SMTP_PASS_FILE": "",
                           "LIMIT_PER_IP_DAY": "1000", "LIMIT_TOTAL_DAY": "1000"})
        cls.settings = bw_forms.Settings()
        cls.store = bw_forms.Store(cls.settings)
        cls.server = bw_forms.ThreadingHTTPServer(("127.0.0.1", 0), bw_forms.make_handler(cls.settings, cls.store))
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.folder.cleanup()

    def call(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=20)
        connection.request(method, path, body=body, headers=headers or {})
        response = connection.getresponse()
        data = response.read()
        connection.close()
        return response, data

    def post_form(self, path, fields, files=None, origin=ORIGIN):
        body, kind = multipart(fields, files)
        headers = {"Content-Type": kind, "Content-Length": str(len(body))}
        if origin:
            headers["Origin"] = origin
        response, data = self.call("POST", path, body, headers)
        return response.status, json.loads(data)

    def rows(self, sql, arguments=()):
        with closing(sqlite3.connect(self.settings.database)) as db:
            return db.execute(sql, arguments).fetchall()

    def manuscript_fields(self, email):
        return {"authorName": "Check Author", "penName": "", "email": email, "phone": "+1 212 555 0100", "title": "A Checked Title",
                "genre": "Fiction", "wordCount": "54000", "publicationStatus": "Unpublished", "targetMarket": "United States",
                "description": "A description used by the checks.", "rightsConfirmed": "on", "reviewConsent": "on", "privacyConsent": "on"}

    def test_health(self):
        response, data = self.call("GET", "/api/health")
        self.assertEqual(response.status, 200)
        self.assertTrue(json.loads(data)["ok"])

    def test_contact_is_saved_and_queued(self):
        status, result = self.post_form("/api/contact", {"name": "Reader", "email": "reader@example.com", "topic": "Press or partnership", "message": "Hello\nthere"})
        self.assertEqual(status, 201)
        self.assertTrue(result["received"])
        self.assertEqual(len(self.rows("SELECT id FROM contact_messages WHERE id = ?", (result["receiptId"],))), 1)
        self.assertEqual(len(self.rows("SELECT id FROM outbox WHERE kind = 'contact' AND reference = ? AND sent_at IS NULL", (result["receiptId"],))), 1)

    def test_contact_needs_every_field(self):
        status, result = self.post_form("/api/contact", {"name": "Reader", "email": "not-an-email", "topic": "x", "message": "x"})
        self.assertEqual(status, 400)
        self.assertIn("complete every field", result["error"])

    def test_hidden_field_catches_bots(self):
        before = len(self.rows("SELECT id FROM contact_messages"))
        status, result = self.post_form("/api/contact", {"name": "Bot", "email": "bot@example.com", "topic": "x", "message": "x", "website": "http://spam.example"})
        self.assertEqual(status, 201)
        self.assertNotIn("receiptId", result)
        self.assertEqual(len(self.rows("SELECT id FROM contact_messages")), before)

    def test_other_sites_cannot_post(self):
        status, _ = self.post_form("/api/contact", {"name": "X", "email": "x@example.com", "topic": "x", "message": "x"}, origin="https://elsewhere.example")
        self.assertEqual(status, 403)

    def test_contact_limit_per_sender(self):
        for _ in range(5):
            status, _ = self.post_form("/api/contact", {"name": "Many", "email": "many@example.com", "topic": "t", "message": "m"})
            self.assertEqual(status, 201)
        status, _ = self.post_form("/api/contact", {"name": "Many", "email": "many@example.com", "topic": "t", "message": "m"})
        self.assertEqual(status, 429)

    def test_manuscript_review_and_retention(self):
        status, result = self.post_form("/api/distribution", self.manuscript_fields("author@example.com"), {"manuscript": ("My Book (final).pdf", "application/pdf", PDF)})
        self.assertEqual(status, 201, result)
        submission = result["receiptId"]
        row = self.rows("SELECT storage_key, original_file_name, status FROM manuscript_submissions WHERE id = ?", (submission,))[0]
        self.assertEqual(row[1], "My-Book-final-.pdf")
        path = self.store.file_path(row[0])
        self.assertTrue(os.path.exists(path))
        self.assertEqual(len(self.rows("SELECT id FROM outbox WHERE reference = ?", (submission,))), 2)

        # The private link sits in the queued team email.
        raw = bytes(self.rows("SELECT message FROM outbox WHERE kind = 'team' AND reference = ?", (submission,))[0][0])
        message = bw_forms.BytesParser(policy=bw_forms.policy.SMTP).parsebytes(raw)
        text = message.get_body(preferencelist=("plain",)).get_content()
        token = re.search(r"/review\?id=%s&token=([A-Za-z0-9_%%-]+)" % submission, text).group(1)

        response, data = self.call("GET", "/api/manuscripts/%s/review?token=%s" % (submission, token))
        self.assertEqual(response.status, 200)
        self.assertEqual(json.loads(data)["submission"]["title"], "A Checked Title")
        response, _ = self.call("GET", "/api/manuscripts/%s/review?token=wrong" % submission)
        self.assertEqual(response.status, 404)

        response, data = self.call("GET", "/api/manuscripts/%s?token=%s" % (submission, token))
        self.assertEqual(response.status, 200)
        self.assertEqual(data, PDF)
        self.assertIn("attachment", response.getheader("Content-Disposition"))

        body = json.dumps({"decision": "rejected"}).encode()
        response, data = self.call("POST", "/api/manuscripts/%s/review?token=%s" % (submission, token), body,
                                   {"Content-Type": "application/json", "Content-Length": str(len(body)), "Origin": ORIGIN})
        self.assertEqual(response.status, 200)
        self.assertEqual(json.loads(data)["status"], "rejected")
        self.assertEqual(self.store.purge_expired(), 0)  # still inside the 30 days
        with closing(sqlite3.connect(self.settings.database)) as db:
            db.execute("UPDATE manuscript_submissions SET delete_after = datetime('now', '-1 minute') WHERE id = ?", (submission,))
            db.commit()
        self.assertEqual(self.store.purge_expired(), 1)
        self.assertFalse(os.path.exists(path))

    def test_manuscript_file_rules(self):
        status, result = self.post_form("/api/distribution", self.manuscript_fields("rules@example.com"), {"manuscript": ("notes.txt", "text/plain", b"hello")})
        self.assertEqual(status, 400)
        self.assertIn("PDF, DOC, or DOCX", result["error"])
        fields = self.manuscript_fields("rules@example.com")
        del fields["privacyConsent"]
        status, result = self.post_form("/api/distribution", fields, {"manuscript": ("book.pdf", "application/pdf", PDF)})
        self.assertEqual(status, 400)
        self.assertIn("confirmations", result["error"])

    def test_oversized_upload_is_refused_before_reading(self):
        response, data = self.call("POST", "/api/distribution", b"x", {"Content-Type": "multipart/form-data; boundary=x", "Content-Length": str(40 * 1024 * 1024), "Origin": ORIGIN})
        self.assertEqual(response.status, 413)

    def test_email_keeps_reader_text_out_of_headers(self):
        message = bw_forms.build_message(self.settings, "team@example.com", "Website enquiry: hello\r\nBcc: other@example.com", "text", "<p>html</p>")
        self.assertNotIn("\n", str(message["Subject"]))
        self.assertIsNone(message["Bcc"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
