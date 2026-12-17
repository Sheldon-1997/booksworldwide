#!/usr/bin/env python3
"""Forms service for booksworldwide.net.

The website's contact form and manuscript submission form post here. Every
submission is written to disk first, then emailed through the business's own
mailbox. Mail that cannot be sent stays in a queue and is tried again every
few minutes, so an accepted submission is never lost.

It also serves the private review page for the team: a link in the
notification email opens the submission, offers the manuscript file, and
records a select or reject decision. A rejected manuscript file is deleted
30 days after the decision.

Standard library only: nothing to install besides Python 3.8 or newer.
Settings come from environment variables (see install.sh). The mailbox
password is read from a private file on the server and is never logged.
"""

import hashlib
import html
import json
import os
import re
import secrets
import smtplib
import sqlite3
import ssl
import sys
import threading
import time
import uuid
from contextlib import contextmanager
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import formataddr, formatdate, make_msgid
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, quote, unquote, urlsplit

try:
    from http.server import ThreadingHTTPServer
except ImportError:  # Python 3.6
    from socketserver import ThreadingMixIn

    class ThreadingHTTPServer(ThreadingMixIn, HTTPServer):
        daemon_threads = True

BUSINESS_NAME = "Books Worldwide"
MAIL_DOMAIN = "booksworldwide.net"
BUSINESS_ADDRESS = "420 Lexington Ave #400, New York, NY 10170, United States"
DEFAULT_ADDRESS = "info@booksworldwide.net"

EMAIL_PATTERN = re.compile(r"^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$")
MANUSCRIPT_TYPES = {
    "pdf": "application/pdf",
    "doc": "application/msword",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}
MAX_MANUSCRIPT_BYTES = 25 * 1024 * 1024
MAX_UPLOAD_BYTES = 28 * 1024 * 1024
MAX_CONTACT_BYTES = 64 * 1024

SCHEMA = """
CREATE TABLE IF NOT EXISTS manuscript_submissions (
  id TEXT PRIMARY KEY,
  author_name TEXT NOT NULL,
  pen_name TEXT,
  email TEXT NOT NULL,
  phone TEXT NOT NULL,
  title TEXT NOT NULL,
  genre TEXT NOT NULL,
  word_count INTEGER NOT NULL,
  publication_status TEXT NOT NULL,
  target_market TEXT NOT NULL,
  description TEXT NOT NULL,
  original_file_name TEXT NOT NULL,
  storage_key TEXT NOT NULL UNIQUE,
  file_size INTEGER NOT NULL,
  mime_type TEXT NOT NULL,
  review_token_hash TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL DEFAULT 'pending',
  rejected_at TEXT,
  delete_after TEXT,
  client_ip TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_manuscripts_email_created ON manuscript_submissions (email, created_at);
CREATE INDEX IF NOT EXISTS idx_manuscripts_rejected ON manuscript_submissions (status, delete_after);
CREATE TABLE IF NOT EXISTS contact_messages (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  topic TEXT NOT NULL,
  message TEXT NOT NULL,
  client_ip TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_contact_email_created ON contact_messages (email, created_at);
CREATE TABLE IF NOT EXISTS outbox (
  id TEXT PRIMARY KEY,
  kind TEXT NOT NULL,
  reference TEXT NOT NULL,
  message BLOB NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0,
  sent_at TEXT,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_outbox_waiting ON outbox (sent_at, created_at);
"""


def env(name, default=""):
    return os.environ.get(name, default).strip()


class Settings:
    def __init__(self):
        self.bind = env("FORMS_BIND", "127.0.0.1")
        self.port = int(env("FORMS_PORT", "8791"))
        self.public_origin = env("PUBLIC_ORIGIN", "https://www.booksworldwide.net").rstrip("/")
        self.origins = {o.strip().rstrip("/") for o in env(
            "ALLOWED_ORIGINS", "https://www.booksworldwide.net,https://booksworldwide.net").split(",") if o.strip()}
        self.smtp_host = env("SMTP_HOST", "smtpout.secureserver.net")
        self.smtp_port = int(env("SMTP_PORT", "465"))
        self.smtp_user = env("SMTP_USER", DEFAULT_ADDRESS)
        # The password is read from a private file on the server (SMTP_PASS_FILE),
        # so it never sits in a unit file, a command line, or this code.
        self.smtp_pass = os.environ.get("SMTP_PASS", "")
        password_file = env("SMTP_PASS_FILE")
        if not self.smtp_pass and password_file and os.path.exists(password_file):
            with open(password_file, encoding="utf-8") as handle:
                self.smtp_pass = handle.read().rstrip("\r\n")
        self.mail_to = env("MAIL_TO") or self.smtp_user
        self.data_dir = env("DATA_DIR", "/var/lib/bw-forms")
        self.retry_seconds = int(env("RETRY_SECONDS", "300"))
        # One visitor address: a handful of submissions in a day.
        self.per_ip_day = int(env("LIMIT_PER_IP_DAY", "30"))
        # Everyone together: stops the forms being used to flood the inbox.
        self.total_day = int(env("LIMIT_TOTAL_DAY", "400"))

    @property
    def database(self):
        return os.path.join(self.data_dir, "forms.sqlite3")

    @property
    def files_dir(self):
        return os.path.join(self.data_dir, "manuscripts")


def note(text):
    """A line in the service log. Never contains the password or submitted text."""
    sys.stderr.write("%s %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), text))
    sys.stderr.flush()


def clean(value, limit):
    """Text with control characters removed and length capped. Line breaks are kept."""
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", " ", str(value if value is not None else ""))
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()[:limit]


def clean_line(value, limit=200):
    """One line of text: safe inside an email header."""
    return re.sub(r"\s+", " ", clean(value, limit)).strip()


def valid_email(value):
    return bool(EMAIL_PATTERN.match(value)) and len(value) <= 254


def safe_file_name(value):
    name = re.sub(r"[^a-zA-Z0-9._-]+", "-", os.path.basename(str(value or "")).strip())
    name = name.strip("-.")[-120:]
    return name or "manuscript"


def sha256(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def parse_form(content_type, body):
    """Reads a posted form. Returns ({name: text}, {name: (file name, type, bytes)})."""
    fields, files = {}, {}
    kind = (content_type or "").split(";")[0].strip().lower()
    if kind == "application/x-www-form-urlencoded":
        for name, values in parse_qs(body.decode("utf-8", "replace"), keep_blank_values=True).items():
            fields[name] = values[0]
        return fields, files
    if kind != "multipart/form-data":
        raise ValueError("unsupported form encoding")
    header = ("Content-Type: %s\r\nMIME-Version: 1.0\r\n\r\n" % content_type).encode("utf-8")
    parsed = BytesParser(policy=policy.HTTP).parsebytes(header + body)
    if not parsed.is_multipart():
        raise ValueError("form could not be read")
    for part in parsed.iter_parts():
        name = part.get_param("name", header="content-disposition")
        if not name:
            continue
        file_name = part.get_filename()
        payload = part.get_payload(decode=True) or b""
        if file_name is not None:
            files[name] = (file_name, (part.get_content_type() or "").lower(), payload)
        else:
            fields[name] = payload.decode(part.get_content_charset() or "utf-8", "replace")
    return fields, files


# ---------------------------------------------------------------- email
def email_html(eyebrow, title, intro, rows, section_title="", message="", action=None):
    def cell(label, value, href=""):
        shown = html.escape(value or "Not provided")
        if href and re.match(r"^(https://|mailto:|tel:)", href, re.I):
            shown = '<a href="%s" style="color:#1557c0;text-decoration:underline;">%s</a>' % (html.escape(href, quote=True), shown)
        return (
            '<tr><td style="width:175px;padding:10px 18px 10px 0;vertical-align:top;color:#25211d;font-size:14px;font-weight:700;line-height:1.45;">%s</td>'
            '<td style="padding:10px 0;vertical-align:top;color:#403a34;font-size:14px;line-height:1.55;word-break:break-word;">%s</td></tr>'
            % (html.escape(label), shown))

    body_rows = "".join(cell(*row) for row in rows)
    intro_html = '<p style="margin:12px 0 0;color:#5e554d;font-size:15px;line-height:1.65;">%s</p>' % html.escape(intro) if intro else ""
    message_html = (
        '<tr><td style="padding:8px 34px 30px;"><h2 style="margin:0 0 12px;color:#211e1b;font-size:18px;line-height:1.3;">%s</h2>'
        '<div style="padding:18px 20px;border:1px solid #ded5c8;background:#fffdf8;color:#403a34;font-size:14px;line-height:1.7;white-space:pre-wrap;">%s</div></td></tr>'
        % (html.escape(section_title or "Message"), html.escape(message)) if message else "")
    action_html = ""
    if action and re.match(r"^(https://|mailto:|tel:)", action[1], re.I):
        action_html = (
            '<tr><td style="padding:0 34px 34px;"><a href="%s" style="display:inline-block;padding:14px 22px;border-radius:999px;background:#211e1b;color:#ffffff;font-size:13px;font-weight:700;text-decoration:none;">%s</a></td></tr>'
            % (html.escape(action[1], quote=True), html.escape(action[0])))
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>'
        '<body style="margin:0;padding:0;background:#f4efe6;font-family:Arial,Helvetica,sans-serif;">'
        '<table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="width:100%%;background:#f4efe6;"><tr><td align="center" style="padding:28px 14px;">'
        '<table role="presentation" width="640" cellspacing="0" cellpadding="0" border="0" style="width:100%%;max-width:640px;border:1px solid #ded5c8;background:#ffffff;">'
        '<tr><td style="padding:22px 34px;background:#211e1b;color:#ffffff;"><span style="font-family:Georgia,\'Times New Roman\',serif;font-size:22px;font-weight:700;letter-spacing:-0.4px;">BOOKS</span>'
        '<span style="margin-left:7px;color:#e16043;font-size:11px;font-weight:800;letter-spacing:1.1px;">WORLDWIDE</span></td></tr>'
        '<tr><td style="padding:34px 34px 20px;"><p style="margin:0;color:#b54531;font-size:11px;font-weight:800;letter-spacing:1.25px;text-transform:uppercase;">%s</p>'
        '<h1 style="margin:9px 0 0;color:#211e1b;font-family:Georgia,\'Times New Roman\',serif;font-size:30px;font-weight:500;line-height:1.2;">%s</h1>%s</td></tr>'
        '<tr><td style="padding:0 34px 26px;"><table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="width:100%%;border-top:1px solid #ded5c8;border-bottom:1px solid #ded5c8;">%s</table></td></tr>'
        '%s%s'
        '<tr><td style="padding:22px 34px;border-top:1px solid #ded5c8;background:#faf7f1;color:#71675f;font-size:12px;line-height:1.65;"><strong style="color:#211e1b;">%s</strong><br>%s<br>'
        '<a href="mailto:%s" style="color:#1557c0;">%s</a></td></tr></table></td></tr></table></body></html>'
        % (html.escape(eyebrow), html.escape(title), intro_html, body_rows, message_html, action_html,
           html.escape(BUSINESS_NAME), html.escape(BUSINESS_ADDRESS), DEFAULT_ADDRESS, DEFAULT_ADDRESS))


def build_message(settings, to, subject, text, html_body, reply_to="", reference=""):
    message = EmailMessage()
    message["Subject"] = clean_line(subject, 180)
    message["From"] = formataddr((BUSINESS_NAME, settings.smtp_user))
    message["To"] = to
    if reply_to and valid_email(reply_to):
        message["Reply-To"] = reply_to
    message["Date"] = formatdate(localtime=False)
    message["Message-ID"] = make_msgid(idstring=reference or None, domain=MAIL_DOMAIN)
    message.set_content(text)
    message.add_alternative(html_body, subtype="html")
    return message


def smtp_open(settings):
    context = ssl.create_default_context()
    if settings.smtp_port == 465:
        return smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port, timeout=25, context=context)
    server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=25)
    server.starttls(context=context)
    return server


def send_bytes(settings, raw):
    """Sends one stored message through the business mailbox. Raises on failure."""
    message = BytesParser(policy=policy.SMTP).parsebytes(raw)
    server = smtp_open(settings)
    try:
        server.login(settings.smtp_user, settings.smtp_pass)
        server.send_message(message)
    finally:
        try:
            server.quit()
        except Exception:
            pass


def check_login(settings):
    """Signs in to the mailbox without sending anything. Raises on failure."""
    server = smtp_open(settings)
    try:
        server.login(settings.smtp_user, settings.smtp_pass)
    finally:
        try:
            server.quit()
        except Exception:
            pass


# ---------------------------------------------------------------- storage
class Store:
    """Submissions, the mail queue and manuscript files on this server's disk."""

    def __init__(self, settings):
        self.settings = settings
        self.lock = threading.Lock()
        os.makedirs(settings.data_dir, mode=0o700, exist_ok=True)
        os.makedirs(settings.files_dir, mode=0o700, exist_ok=True)
        with self.connect() as db:
            db.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        """One short transaction: committed on success, rolled back on error, always closed."""
        db = sqlite3.connect(self.settings.database, timeout=20)
        db.row_factory = sqlite3.Row
        try:
            yield db
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    def recent(self, table, email, minutes=15):
        with self.connect() as db:
            row = db.execute(
                "SELECT COUNT(*) AS total FROM %s WHERE email = ? AND created_at >= datetime('now', ?)" % table,
                (email, "-%d minutes" % minutes)).fetchone()
        return int(row["total"])

    def today(self, ip=None):
        total = 0
        with self.connect() as db:
            for table in ("manuscript_submissions", "contact_messages"):
                if ip is None:
                    row = db.execute("SELECT COUNT(*) AS total FROM %s WHERE created_at >= datetime('now', '-1 day')" % table).fetchone()
                else:
                    row = db.execute("SELECT COUNT(*) AS total FROM %s WHERE client_ip = ? AND created_at >= datetime('now', '-1 day')" % table, (ip,)).fetchone()
                total += int(row["total"])
        return total

    def file_path(self, storage_key):
        path = os.path.realpath(os.path.join(self.settings.files_dir, storage_key))
        root = os.path.realpath(self.settings.files_dir)
        if not path.startswith(root + os.sep):
            raise ValueError("bad storage key")
        return path

    def save_file(self, storage_key, data):
        path = self.file_path(storage_key)
        os.makedirs(os.path.dirname(path), mode=0o700, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())

    def remove_file(self, storage_key):
        try:
            path = self.file_path(storage_key)
            os.remove(path)
            os.rmdir(os.path.dirname(path))
        except (OSError, ValueError):
            pass

    def queue(self, db, kind, reference, message):
        db.execute("INSERT INTO outbox (id, kind, reference, message) VALUES (?, ?, ?, ?)",
                   (uuid.uuid4().hex, kind, reference, bytes(message)))

    def waiting(self):
        with self.connect() as db:
            return db.execute("SELECT id, kind, reference, message FROM outbox WHERE sent_at IS NULL ORDER BY created_at LIMIT 50").fetchall()

    def waiting_count(self):
        with self.connect() as db:
            return int(db.execute("SELECT COUNT(*) AS total FROM outbox WHERE sent_at IS NULL").fetchone()["total"])

    def mark_sent(self, outbox_id):
        with self.connect() as db:
            # The stored copy is cleared once delivered; the submission itself stays in its own table.
            db.execute("UPDATE outbox SET sent_at = CURRENT_TIMESTAMP, message = x'' WHERE id = ?", (outbox_id,))

    def mark_attempt(self, outbox_id):
        with self.connect() as db:
            db.execute("UPDATE outbox SET attempts = attempts + 1 WHERE id = ?", (outbox_id,))

    def purge_expired(self):
        """Deletes manuscript files whose 30 day period after rejection has passed."""
        with self.connect() as db:
            rows = db.execute(
                "SELECT id, storage_key FROM manuscript_submissions WHERE status = 'rejected' AND delete_after IS NOT NULL "
                "AND delete_after <= CURRENT_TIMESTAMP LIMIT 25").fetchall()
            for row in rows:
                self.remove_file(row["storage_key"])
                db.execute("DELETE FROM manuscript_submissions WHERE id = ?", (row["id"],))
        return len(rows)

    def submission(self, submission_id, token):
        if not token or len(token) > 160:
            return None
        with self.connect() as db:
            return db.execute("SELECT * FROM manuscript_submissions WHERE id = ? AND review_token_hash = ?",
                              (submission_id, sha256(token))).fetchone()


def deliver_waiting(settings, store):
    """Tries every queued email once. Returns how many were sent."""
    if not settings.smtp_pass:
        return 0
    sent = 0
    for row in store.waiting():
        try:
            send_bytes(settings, bytes(row["message"]))
        except Exception as error:  # Any mail failure: keep the message and retry later.
            store.mark_attempt(row["id"])
            note("%s email for %s not sent yet: %s" % (row["kind"], row["reference"], type(error).__name__))
            continue
        store.mark_sent(row["id"])
        sent += 1
        note("%s email for %s sent" % (row["kind"], row["reference"]))
    return sent


def background_loop(settings, store, stop):
    while not stop.wait(settings.retry_seconds):
        try:
            deliver_waiting(settings, store)
            removed = store.purge_expired()
            if removed:
                note("%d rejected manuscript file(s) deleted after 30 days" % removed)
        except Exception as error:
            note("background task failed: %s" % type(error).__name__)


# ---------------------------------------------------------------- handlers
def handle_contact(settings, store, fields, ip):
    name = clean_line(fields.get("name"), 120)
    email = clean_line(fields.get("email"), 254).lower()
    topic = clean_line(fields.get("topic"), 100)
    message = clean(fields.get("message"), 5000)
    if not name or not valid_email(email) or not topic or not message:
        return 400, {"error": "Please complete every field."}
    if store.recent("contact_messages", email) >= 5:
        return 429, {"error": "Too many recent messages. Please wait 15 minutes and try again."}

    message_id = str(uuid.uuid4())
    mail = build_message(
        settings, settings.mail_to, "Website enquiry: %s" % topic,
        "\n".join(["Message ID: %s" % message_id, "From: %s <%s>" % (name, email), "Topic: %s" % topic, "", message]),
        email_html("Website Contact Form", "New Website Enquiry", "A new message has been submitted through booksworldwide.net.",
                   [("Message ID", message_id), ("Name", name), ("Email", email, "mailto:%s" % email), ("Topic", topic)],
                   "Message", message, ("Reply to Sender", "mailto:%s" % email)),
        reply_to=email, reference=message_id)
    with store.connect() as db:
        db.execute("INSERT INTO contact_messages (id, name, email, topic, message, client_ip) VALUES (?, ?, ?, ?, ?, ?)",
                   (message_id, name, email, topic, message, ip))
        store.queue(db, "contact", message_id, mail)
    deliver_waiting(settings, store)
    return 201, {"received": True, "receiptId": message_id}


def handle_distribution(settings, store, fields, files, ip):
    author = clean_line(fields.get("authorName"), 120)
    pen_name = clean_line(fields.get("penName"), 120) or None
    email = clean_line(fields.get("email"), 254).lower()
    phone = clean_line(fields.get("phone"), 50)
    title = clean_line(fields.get("title"), 200)
    genre = clean_line(fields.get("genre"), 80)
    status = clean_line(fields.get("publicationStatus"), 80)
    market = clean_line(fields.get("targetMarket"), 80)
    description = clean(fields.get("description"), 5000)
    try:
        word_count = int(clean_line(fields.get("wordCount"), 12))
    except ValueError:
        word_count = 0

    if not author or not valid_email(email) or not phone or not title or not genre or word_count < 1 or not description:
        return 400, {"error": "Please complete every required field."}
    upload = files.get("manuscript")
    extension = upload[0].rsplit(".", 1)[-1].lower() if upload and "." in upload[0] else ""
    if (not upload or not upload[2] or len(upload[2]) > MAX_MANUSCRIPT_BYTES
            or extension not in MANUSCRIPT_TYPES or upload[1] not in MANUSCRIPT_TYPES.values()):
        return 400, {"error": "Attach a PDF, DOC, or DOCX manuscript no larger than 25 MB."}
    if any(fields.get(name) != "on" for name in ("rightsConfirmed", "reviewConsent", "privacyConsent")):
        return 400, {"error": "All submission confirmations are required."}
    if store.recent("manuscript_submissions", email) >= 3:
        return 429, {"error": "Too many recent submissions. Please wait 15 minutes and try again."}

    submission_id = str(uuid.uuid4())
    token = secrets.token_urlsafe(48)
    file_name = safe_file_name(upload[0])
    storage_key = "%s/%s/%s" % (time.strftime("%Y/%m", time.gmtime()), submission_id, file_name)
    store.save_file(storage_key, upload[2])

    review_url = "%s/review?id=%s&token=%s" % (settings.public_origin, quote(submission_id), quote(token))
    team_mail = build_message(
        settings, settings.mail_to, "New manuscript: %s" % title,
        "\n".join([
            "A new distribution request has been received.", "",
            "Receipt: %s" % submission_id, "Author: %s%s" % (author, " (%s)" % pen_name if pen_name else ""),
            "Email: %s" % email, "Phone: %s" % phone, "Title: %s" % title, "Genre: %s" % genre,
            "Word count: %s" % word_count, "Publication status: %s" % status, "Target market: %s" % market,
            "", description, "", "Private review page: %s" % review_url]),
        email_html("Author Submission", "New Manuscript Distribution Request",
                   "A new manuscript has been submitted to Books Worldwide and is ready for team review.",
                   [("Receipt ID", submission_id), ("Author", author), ("Pen name", pen_name or "Not provided"),
                    ("Email", email, "mailto:%s" % email), ("Contact number", phone), ("Book title", title), ("Genre", genre),
                    ("Word count", "{:,}".format(word_count)), ("Publication status", status or "Not provided"),
                    ("Target market", market or "Not provided"), ("Manuscript file", file_name)],
                   "Book Description", description, ("Open Private Review Page", review_url)),
        reply_to=email, reference=submission_id)
    author_mail = build_message(
        settings, email, "Books Worldwide received \u201c%s\u201d" % title,
        "\n".join([
            "Hello %s," % author, "", "We received your manuscript distribution request for \u201c%s\u201d." % title,
            "Your receipt ID is %s." % submission_id, "",
            "Our team will review the submission for editorial fit, audience, production readiness, and distribution potential. "
            "Submission does not guarantee selection or retail placement.",
            "If the manuscript is rejected, its stored file is scheduled for deletion within 30 days of rejection.", "",
            BUSINESS_NAME, DEFAULT_ADDRESS]),
        email_html("Submission Confirmation", "Your Manuscript Has Been Received",
                   "Hello %s. Thank you for submitting your manuscript to Books Worldwide." % author,
                   [("Book title", title), ("Author", author), ("Receipt ID", submission_id), ("Current status", "Queued for team review"),
                    ("File retention", "Rejected manuscript files are scheduled for deletion within 30 days of rejection.")],
                   "What Happens Next",
                   "Our team will review the submission for editorial fit, audience, production readiness, and distribution potential. "
                   "Submission does not guarantee selection or retail placement.",
                   ("Contact Books Worldwide", "mailto:%s" % DEFAULT_ADDRESS)),
        reply_to=settings.mail_to, reference="author-" + submission_id)

    try:
        with store.connect() as db:
            db.execute(
                "INSERT INTO manuscript_submissions (id, author_name, pen_name, email, phone, title, genre, word_count, publication_status, "
                "target_market, description, original_file_name, storage_key, file_size, mime_type, review_token_hash, client_ip) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (submission_id, author, pen_name, email, phone, title, genre, word_count, status, market, description, file_name,
                 storage_key, len(upload[2]), MANUSCRIPT_TYPES[extension], sha256(token), ip))
            store.queue(db, "team", submission_id, team_mail)
            store.queue(db, "author", submission_id, author_mail)
    except Exception:
        store.remove_file(storage_key)
        raise
    deliver_waiting(settings, store)
    with store.connect() as db:
        confirmation = db.execute("SELECT sent_at FROM outbox WHERE kind = 'author' AND reference = ?", (submission_id,)).fetchone()
    return 201, {"received": True, "receiptId": submission_id, "confirmationSent": bool(confirmation and confirmation["sent_at"])}


def public_record(row):
    return {
        "id": row["id"], "authorName": row["author_name"], "penName": row["pen_name"], "email": row["email"], "phone": row["phone"],
        "title": row["title"], "genre": row["genre"], "wordCount": row["word_count"], "publicationStatus": row["publication_status"],
        "targetMarket": row["target_market"], "description": row["description"], "originalFileName": row["original_file_name"],
        "status": row["status"], "rejectedAt": row["rejected_at"], "deleteAfter": row["delete_after"], "createdAt": row["created_at"],
    }


def make_handler(settings, store):
    class Handler(BaseHTTPRequestHandler):
        server_version = "forms"
        sys_version = ""
        protocol_version = "HTTP/1.1"

        def log_message(self, *arguments):  # Quiet: the service log carries only our own notes.
            pass

        def setup(self):
            super().setup()
            self.connection.settimeout(60)

        def origin_allowed(self):
            value = (self.headers.get("Origin") or "").rstrip("/")
            return not value or value in settings.origins

        def reply(self, status, body):
            data = json.dumps(body).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "private, no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(data)
            self.close_connection = True

        def read_body(self, limit):
            try:
                length = int(self.headers.get("Content-Length") or "0")
            except ValueError:
                length = 0
            if length <= 0:
                return None, 400
            if length > limit:
                return None, 413
            data = b""
            while len(data) < length:
                chunk = self.rfile.read(min(1024 * 1024, length - len(data)))
                if not chunk:
                    break
                data += chunk
            return (data, 200) if len(data) == length else (None, 400)

        def route(self):
            parts = urlsplit(self.path)
            query = parse_qs(parts.query)
            return parts.path.rstrip("/") or "/", (query.get("token") or [""])[0]

        def do_GET(self):
            path, token = self.route()
            if path in ("/health", "/api/health"):
                return self.reply(200, {"ok": True, "waiting": store.waiting_count()})
            match = re.match(r"^/api/manuscripts/([A-Za-z0-9-]{1,64})(/review)?$", path)
            if not match:
                return self.reply(404, {"error": "Not found"})
            row = store.submission(unquote(match.group(1)), token)
            if not row:
                return self.reply(404, {"error": "Not found"})
            if match.group(2):
                return self.reply(200, {"submission": public_record(row)})
            try:
                with open(store.file_path(row["storage_key"]), "rb") as handle:
                    data = handle.read()
            except (OSError, ValueError):
                return self.reply(410, {"error": "File unavailable"})
            self.send_response(200)
            self.send_header("Content-Type", row["mime_type"])
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Content-Disposition", "attachment; filename*=UTF-8''%s" % quote(row["original_file_name"]))
            self.send_header("Cache-Control", "private, no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(data)
            self.close_connection = True

        def do_POST(self):
            path, token = self.route()
            if not self.origin_allowed():
                return self.reply(403, {"error": "This form can only be used on the website."})
            ip = clean_line(self.headers.get("X-Real-IP") or self.client_address[0], 60)
            try:
                match = re.match(r"^/api/manuscripts/([A-Za-z0-9-]{1,64})/review$", path)
                if match:
                    return self.review_decision(unquote(match.group(1)), token)
                if path not in ("/api/contact", "/api/distribution"):
                    return self.reply(404, {"error": "Not found"})
                body, status = self.read_body(MAX_CONTACT_BYTES if path == "/api/contact" else MAX_UPLOAD_BYTES)
                if body is None:
                    return self.reply(status, {"error": "The upload is too large." if status == 413 else "The form could not be read."})
                try:
                    fields, files = parse_form(self.headers.get("Content-Type", ""), body)
                except Exception:
                    return self.reply(400, {"error": "The form could not be read."})
                # Bots fill the hidden field. They are told it worked and nothing is saved.
                if clean_line(fields.get("website"), 200):
                    return self.reply(201, {"received": True})
                if store.today(ip) >= settings.per_ip_day or store.today() >= settings.total_day:
                    return self.reply(429, {"error": "Too many submissions were sent. Please email %s." % DEFAULT_ADDRESS})
                if path == "/api/contact":
                    status, result = handle_contact(settings, store, fields, ip)
                else:
                    status, result = handle_distribution(settings, store, fields, files, ip)
                return self.reply(status, result)
            except Exception as error:
                note("request to %s failed: %s" % (path, type(error).__name__))
                message = ("We could not send your message. Please email %s." if path == "/api/contact"
                           else "We could not receive the manuscript. Please try again or email %s.") % DEFAULT_ADDRESS
                return self.reply(500, {"error": message})

        def review_decision(self, submission_id, token):
            row = store.submission(submission_id, token)
            if not row:
                return self.reply(404, {"error": "Not found"})
            body, _ = self.read_body(4096)
            try:
                decision = json.loads((body or b"{}").decode("utf-8")).get("decision")
            except (ValueError, AttributeError, UnicodeDecodeError):
                decision = None
            if decision not in ("selected", "rejected"):
                return self.reply(400, {"error": "Invalid decision"})
            with store.connect() as db:
                if decision == "rejected":
                    db.execute("UPDATE manuscript_submissions SET status = 'rejected', rejected_at = CURRENT_TIMESTAMP, "
                               "delete_after = datetime('now', '+30 days') WHERE id = ?", (submission_id,))
                else:
                    db.execute("UPDATE manuscript_submissions SET status = 'selected', rejected_at = NULL, delete_after = NULL WHERE id = ?",
                               (submission_id,))
            return self.reply(200, {"updated": True, "status": decision})

    return Handler


def main(arguments):
    settings = Settings()
    if arguments[:1] == ["check"]:
        if not settings.smtp_pass:
            sys.exit("The mailbox password file is not set (SMTP_PASS_FILE).")
        check_login(settings)
        print("Mailbox sign-in works: %s through %s:%s" % (settings.smtp_user, settings.smtp_host, settings.smtp_port))
        return
    if arguments[:1] == ["test"]:
        if not settings.smtp_pass:
            sys.exit("The mailbox password file is not set (SMTP_PASS_FILE).")
        mail = build_message(
            settings, settings.mail_to, "Books Worldwide forms: delivery test",
            "Test from the website forms service on the server. If you can read this, delivery works.",
            email_html("Delivery Test", "The Forms Service Can Send Mail", "This is a test from the server that runs the website forms.",
                       [("Mailbox", settings.smtp_user)]),
            reference="test-" + secrets.token_hex(4))
        send_bytes(settings, bytes(mail))
        print("Test email sent to %s" % settings.mail_to)
        return

    store = Store(settings)
    if not settings.smtp_pass:
        note("no mailbox password yet: submissions are saved and their emails wait in the queue")
    stop = threading.Event()
    threading.Thread(target=background_loop, args=(settings, store, stop), daemon=True).start()
    # Anything left from before a restart is sent first.
    threading.Thread(target=lambda: deliver_waiting(settings, store), daemon=True).start()

    server = ThreadingHTTPServer((settings.bind, settings.port), make_handler(settings, store))
    server.daemon_threads = True
    note("listening on %s:%s for %s" % (settings.bind, settings.port, ", ".join(sorted(settings.origins))))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        server.server_close()


if __name__ == "__main__":
    main(sys.argv[1:])
