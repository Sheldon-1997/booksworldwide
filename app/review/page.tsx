"use client";

/* eslint-disable @next/next/no-html-link-for-pages */

import { useEffect, useState } from "react";

type ReviewRecord = {
  id: string;
  authorName: string;
  penName: string | null;
  email: string;
  phone: string;
  title: string;
  genre: string;
  wordCount: number;
  publicationStatus: string;
  targetMarket: string;
  description: string;
  originalFileName: string;
  status: string;
  rejectedAt: string | null;
  deleteAfter: string | null;
  createdAt: string;
};

// Private team page. The link in the notification email carries the
// submission id and its one-off token as query values.
export default function ReviewPage() {
  const [link, setLink] = useState<{ id: string; token: string } | null>(null);
  const [record, setRecord] = useState<ReviewRecord | null>(null);
  const [message, setMessage] = useState("Loading secure submission…");
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    const search = new URLSearchParams(window.location.search);
    const id = search.get("id") || "";
    const token = search.get("token") || "";
    const load = async () => {
      if (!id || !token) {
        setMessage("This private review link is incomplete.");
        return;
      }
      setLink({ id, token });
      try {
        const response = await fetch(`/api/manuscripts/${encodeURIComponent(id)}/review?token=${encodeURIComponent(token)}`, { cache: "no-store" });
        const result = await response.json() as { error?: string; submission?: ReviewRecord };
        if (!response.ok || !result.submission) throw new Error(result.error || "Review link unavailable");
        setRecord(result.submission);
        setMessage("");
      } catch {
        setMessage("This private review link is invalid or no longer available.");
      }
    };
    void Promise.resolve().then(load);
  }, []);

  const decide = async (decision: "selected" | "rejected") => {
    if (!record || !link || saving) return;
    setSaving(true);
    setMessage("Saving decision…");
    try {
      const response = await fetch(`/api/manuscripts/${encodeURIComponent(record.id)}/review?token=${encodeURIComponent(link.token)}`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ decision }),
      });
      if (!response.ok) throw new Error("Decision failed");
      setRecord({ ...record, status: decision });
      setMessage(decision === "rejected" ? "Rejected. The manuscript file is scheduled for deletion in 30 days." : "Selected for follow-up. No distribution agreement has been created yet.");
    } catch {
      setMessage("The decision could not be saved. Please try again.");
    } finally {
      setSaving(false);
    }
  };

  return <main className="review-page">
    <header><a className="brand" href="/"><span>BOOKS</span><span className="brand-worldwide">WORLDWIDE</span></a><span>Private team review</span></header>
    {!record || !link ? <section className="review-loading"><p>{message}</p></section> : <section className="review-card">
      <div className="review-heading"><div><p className="eyebrow">Manuscript review</p><h1>{record.title}</h1><p>Submitted by {record.authorName}{record.penName ? ` as ${record.penName}` : ""}</p></div><strong>{record.status}</strong></div>
      <div className="review-grid"><dl><div><dt>Email</dt><dd><a href={`mailto:${record.email}`}>{record.email}</a></dd></div><div><dt>Phone</dt><dd>{record.phone}</dd></div><div><dt>Genre</dt><dd>{record.genre}</dd></div><div><dt>Word count</dt><dd>{record.wordCount.toLocaleString()}</dd></div><div><dt>Publication status</dt><dd>{record.publicationStatus}</dd></div><div><dt>Target market</dt><dd>{record.targetMarket}</dd></div><div><dt>Submitted</dt><dd>{record.createdAt}</dd></div></dl><article><h2>Synopsis and goals</h2><p>{record.description}</p></article></div>
      <div className="review-actions"><a className="button button-dark" href={`/api/manuscripts/${encodeURIComponent(record.id)}?token=${encodeURIComponent(link.token)}`}>Download {record.originalFileName}</a><button className="button review-select" type="button" onClick={() => decide("selected")} disabled={saving}>Select for follow-up</button><button className="button review-reject" type="button" onClick={() => decide("rejected")} disabled={saving}>Reject manuscript</button></div>
      {message && <p className="form-status" role="status" aria-live="polite">{message}</p>}
    </section>}
  </main>;
}
