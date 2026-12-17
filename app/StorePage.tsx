"use client";

/* eslint-disable react/no-unescaped-entities */

import { FormEvent, PointerEvent, useEffect, useMemo, useRef, useState } from "react";
import { backCover, catalog, frontCover, type SampleBook } from "../lib/catalog";
import { SiteFooter, SiteHeader } from "./SiteChrome";

type PageKind = "books" | "fiction" | "nonfiction" | "romance" | "childrens" | "shipping" | "about" | "privacy" | "terms" | "returns" | "faq" | "contact" | "distribution";

type StoreBook = SampleBook;

const pageCopy: Record<PageKind, { eyebrow: string; title: string; lede: string; color: string }> = {
  books: { eyebrow: "Catalog showcase", title: "A catalog built title by title.", lede: "Browse original sample editions that show how Books Worldwide presents a title across categories. Client titles are added as each distribution release is confirmed.", color: "inner-gold" },
  fiction: { eyebrow: "Fiction distribution", title: "Finding the right shelves for every story.", lede: "Sample fiction editions that show how a title is presented for the retail channels, territories, and reader communities where it can connect.", color: "inner-red" },
  nonfiction: { eyebrow: "Nonfiction distribution", title: "Ideas placed where they can travel.", lede: "Sample editions across history, culture, nature, food, and big ideas, presented the way titles are matched with relevant retail audiences and regions.", color: "inner-green" },
  romance: { eyebrow: "Romance distribution", title: "Category knowledge meets retail reach.", lede: "Sample romance editions, prepared the way titles are positioned for channels where genre readers already look for their next book.", color: "inner-pink" },
  childrens: { eyebrow: "Children's distribution", title: "Books for growing minds, placed with care.", lede: "Sample young reader editions that show how titles are considered for suitable independent, specialty, regional, and high visibility retail channels.", color: "inner-blue" },
  shipping: { eyebrow: "Distribution coverage", title: "Retail reach across every US state.", lede: "Our network data covers 500+ retailer locations in all 50 states and Washington, DC.", color: "inner-blue" },
  about: { eyebrow: "Our company", title: "A distribution team built around the book.", lede: "Books Worldwide reviews manuscripts, prepares selected titles, and coordinates focused retail outreach across a national network.", color: "inner-green" },
  privacy: { eyebrow: "Privacy", title: "Manuscripts and contact details deserve care.", lede: "This policy explains what information Books Worldwide may collect, why it is used, and the choices available to authors and visitors.", color: "inner-gold" },
  terms: { eyebrow: "Terms of use", title: "Clear terms for a professional distribution service.", lede: "The ground rules for using Books Worldwide, submitting material, and viewing catalog information.", color: "inner-gold" },
  returns: { eyebrow: "Submission support", title: "Need to update or withdraw a request?", lede: "Contact our team about a manuscript submission, distributed title, or channel-availability question.", color: "inner-red" },
  faq: { eyebrow: "Frequently asked questions", title: "Straight answers about book distribution.", lede: "Manuscript review, retailer outreach, state coverage, title availability, and what happens after submission.", color: "inner-blue" },
  contact: { eyebrow: "Contact", title: "Talk distribution with us.", lede: "Ask about a manuscript, title availability, retail channel, press inquiry, or distribution opportunity.", color: "inner-green" },
  distribution: { eyebrow: "For authors & publishers", title: "Bring your manuscript to our distribution team.", lede: "We review every complete request for editorial fit, reader potential, production readiness, and distribution opportunity.", color: "inner-red" },
};

const states = ["AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"];

function StoreHeader() {
  return <SiteHeader />;
}

function BookThumb({ book, onOpen }: { book: StoreBook; onOpen: (book: StoreBook) => void }) {
  return <button className="inner-book-card" onClick={() => onOpen(book)}><span className="inner-cover"><img src={frontCover(book)} alt={`${book.title} sample cover`} loading="lazy" decoding="async" /></span><span className="inner-book-copy"><small>{book.category}</small><strong>{book.title}</strong><em>{book.format}</em><b>Sample edition</b></span></button>;
}

function MovingShelf({ books, onOpen, label = "Books in motion" }: { books: StoreBook[]; onOpen: (book: StoreBook) => void; label?: string }) {
  const rail = useRef<HTMLDivElement>(null);
  const drag = useRef({ active: false, x: 0, scroll: 0, moved: false });

  useEffect(() => {
    const timer = window.setInterval(async () => {
      const node = rail.current;
      if (!node || drag.current.active) return;
      const { default: $ } = await import("jquery");
      const max = node.scrollWidth - node.clientWidth;
      const next = node.scrollLeft + Math.max(260, node.clientWidth * .6);
      $(node).stop(true).animate({ scrollLeft: next >= max - 15 ? 0 : next }, 720);
    }, 4300);
    return () => window.clearInterval(timer);
  }, []);

  const pointerDown = (event: PointerEvent<HTMLDivElement>) => {
    if (!rail.current) return;
    drag.current = { active: true, x: event.clientX, scroll: rail.current.scrollLeft, moved: false };
    rail.current.setPointerCapture(event.pointerId);
  };
  const pointerMove = (event: PointerEvent<HTMLDivElement>) => {
    if (!rail.current || !drag.current.active) return;
    const distance = event.clientX - drag.current.x;
    if (Math.abs(distance) > 5) drag.current.moved = true;
    rail.current.scrollLeft = drag.current.scroll - distance;
  };
  const pointerUp = (event: PointerEvent<HTMLDivElement>) => {
    if (!rail.current) return;
    drag.current.active = false;
    rail.current.releasePointerCapture(event.pointerId);
  };

  return <div className="moving-shelf-shell"><div className="moving-shelf-label"><span>{label}</span><small>Drag to explore · click a cover to open</small></div><div className="moving-shelf" ref={rail} onPointerDown={pointerDown} onPointerMove={pointerMove} onPointerUp={pointerUp} onPointerCancel={pointerUp}>{books.map((book, index) => <BookThumb key={`${label}-${book.id}-${index}`} book={book} onOpen={(item) => { if (!drag.current.moved) onOpen(item); }} />)}</div></div>;
}

function StoreFooter({ onOpen }: { onOpen: (book: StoreBook) => void }) {
  void onOpen;
  return <SiteFooter />;
}

function ContactForm() {
  const [status, setStatus] = useState("");
  const [sending, setSending] = useState(false);

  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const form = event.currentTarget;
    setSending(true);
    setStatus("Sending your message…");
    try {
      const response = await fetch("/api/contact", { method: "POST", body: new FormData(form) });
      const result = await response.json() as { error?: string; receiptId?: string };
      if (!response.ok) throw new Error(result.error || "Message failed");
      form.reset();
      setStatus(`Thank you. Your message has been received. Reference: ${result.receiptId}`);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "We could not send your message. Please email info@booksworldwide.net.");
    } finally {
      setSending(false);
    }
  };

  return <form onSubmit={submit}>
    <label className="form-honeypot" aria-hidden="true">Website<input name="website" tabIndex={-1} autoComplete="off" /></label>
    <label>Name<input name="name" autoComplete="name" maxLength={120} required /></label>
    <label>Email<input name="email" type="email" autoComplete="email" maxLength={254} required /></label>
    <label>What can we help with?<select name="topic" required><option>Manuscript submission</option><option>Distribution opportunity</option><option>Distributed title inquiry</option><option>Press or partnership</option><option>Privacy or submission withdrawal</option></select></label>
    <label>Message<textarea name="message" rows={6} maxLength={5000} required /></label>
    <button className="button button-dark" type="submit" disabled={sending}>{sending ? "Sending…" : "Send message"}</button>
    {status && <p className="form-status" role="status" aria-live="polite">{status}</p>}
  </form>;
}

function DistributionForm() {
  const [fileName, setFileName] = useState("");
  const [status, setStatus] = useState("");
  const [sending, setSending] = useState(false);
  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (sending) return;
    const form = event.currentTarget;
    const data = new FormData(form);
    const file = data.get("manuscript") as File | null;
    if (!file || !file.size) { setStatus("Please attach your manuscript before continuing."); return; }
    if (file.size > 25 * 1024 * 1024) { setStatus("The manuscript must be 25 MB or smaller."); return; }
    setSending(true);
    setStatus("Uploading your manuscript securely…");
    try {
      const response = await fetch("/api/distribution", { method: "POST", body: data });
      const result = await response.json() as { error?: string; receiptId?: string; confirmationSent?: boolean };
      if (!response.ok) throw new Error(result.error || "Submission failed");
      form.reset();
      setFileName("");
      setStatus(`Thank you. Your manuscript has been received for team review. Receipt: ${result.receiptId}${result.confirmationSent ? ". A confirmation email has been sent." : "."}`);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "We could not receive the request. Please try again or email info@booksworldwide.net.");
    } finally {
      setSending(false);
    }
  };
  return <section className="distribution-layout section-pad"><aside><p className="eyebrow">Distribution review</p><h2>Tell us about the book.</h2><p>Complete submissions are reviewed for editorial fit, audience, production readiness and distribution potential. Submission does not guarantee selection.</p><div className="submission-notes"><span><strong>Accepted files</strong>PDF, DOC or DOCX</span><span><strong>Maximum size</strong>25 MB</span><span><strong>Helpful details</strong>Genre, word count and target reader</span><span><strong>Team review</strong>Selected authors will be contacted directly</span></div></aside><form className="distribution-form" onSubmit={submit}><div className="form-section-title"><span>Author details</span><small>Required fields are marked *</small></div><div className="form-two"><label>Full name *<input name="authorName" autoComplete="name" required /></label><label>Pen name<input name="penName" /></label></div><div className="form-two"><label>Email address *<input name="email" type="email" autoComplete="email" required /></label><label>Contact number *<input name="phone" type="tel" autoComplete="tel" placeholder="Include country code" required /></label></div><div className="form-section-title"><span>Manuscript details</span></div><label>Manuscript title *<input name="title" required /></label><div className="form-two"><label>Primary genre *<select name="genre" required defaultValue=""><option value="" disabled>Select a genre</option><option>Fiction</option><option>Nonfiction</option><option>Romance</option><option>Mystery & Thriller</option><option>Fantasy & Sci-Fi</option><option>Children's</option><option>Poetry</option><option>Biography & Memoir</option><option>History & Culture</option><option>Other</option></select></label><label>Approximate word count *<input name="wordCount" type="number" min="1" required /></label></div><div className="form-two"><label>Publication status<select name="publicationStatus"><option>Unpublished</option><option>Self-published</option><option>Previously published</option><option>Under contract</option></select></label><label>Target market<select name="targetMarket"><option>United States</option><option>Worldwide</option><option>North America</option><option>Other / unsure</option></select></label></div><label>Short synopsis and distribution goals *<textarea name="description" rows={7} placeholder="Describe the story or subject, ideal reader, current publication status, and what you want from distribution." required /></label><label className="file-drop">Manuscript file *<input name="manuscript" type="file" accept=".pdf,.doc,.docx,application/pdf,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document" required onChange={(event) => setFileName(event.target.files?.[0]?.name || "")} /><span>{fileName || "Choose a PDF, DOC or DOCX file"}</span><small>Maximum 25 MB · submit one complete manuscript</small></label><label className="check-label"><input type="checkbox" name="rightsConfirmed" required /><span>I confirm that I am the author, rights holder, or authorized representative and may submit this manuscript for evaluation.</span></label><label className="check-label"><input type="checkbox" name="reviewConsent" required /><span>I consent to the Books Worldwide team reviewing the manuscript and contacting me about this distribution request.</span></label><label className="check-label"><input type="checkbox" name="privacyConsent" required /><span>I understand that my contact details and manuscript will be used to evaluate and respond to this request, subject to the <a href="/privacy">Privacy Policy</a>.</span></label><button className="button button-dark distribution-submit" type="submit">Submit for review <span>→</span></button>{status && <p className="form-status" role="status">{status}</p>}</form></section>;
}

function PolicyContent({ kind }: { kind: PageKind }) {
  if (kind === "shipping") return <><section className="delivery-map-section"><div className="delivery-map-copy"><p className="eyebrow">US first · worldwide reach</p><h2>Every state. Many destinations. One very well packed book.</h2><p>Orders ship across the entire United States, including Alaska and Hawaii. International availability and timing are shown at checkout for the destination you select.</p><div className="delivery-facts"><span><i aria-hidden="true">50</i><strong>All US states</strong><small>Alaska and Hawaii included</small></span><span><i aria-hidden="true">48h</i><strong>Fast dispatch</strong><small>for in stock books</small></span><span><i aria-hidden="true">✓</i><strong>Tracked delivery</strong><small>on eligible services</small></span></div></div><div className="delivery-map-art"><img src="/worldwide-delivery-map.webp" alt="Illustrated world map showing delivery routes from the United States to international destinations" /></div></section><section className="states-section section-pad"><p className="eyebrow">Coast to coast and beyond</p><h2>Yes, we deliver there.</h2><p>All 50 US states are part of our core delivery network.</p><div className="state-cloud">{states.map((state) => <span key={state}>{state}</span>)}</div><div className="region-grid"><article><strong>Continental US</strong><p>Standard and expedited services shown at checkout.</p></article><article><strong>Alaska & Hawaii</strong><p>Fully supported, with timing based on destination.</p></article><article><strong>Canada & Mexico</strong><p>Available for eligible orders and postal codes.</p></article><article><strong>Worldwide</strong><p>Selected countries served; duties may apply locally.</p></article></div></section></>;
  if (kind === "about") return <><section className="content-split section-pad"><div><p className="eyebrow">Why Books Worldwide</p><h2>Discovery should feel human.</h2></div><div><p>We built a bookstore for the pleasant moment when one book leads to another. Our shelves mix beloved favorites, independent voices, international fiction, young readers' picks and ideas that deserve more room.</p><p>The experience is editorial, colorful and intentionally curious. Every collection is designed to help a real reader find their next real book.</p></div></section><section className="value-grid section-pad"><article><span>✦</span><h3>Hand-picked</h3><p>Thoughtful selections, not an endless algorithmic warehouse.</p></article><article><span>◎</span><h3>Reader-led</h3><p>Recommendations shaped by mood, voice, subject and staying power.</p></article><article><span>↗</span><h3>World-minded</h3><p>Stories and ideas crossing states, countries, languages and generations.</p></article></section></>;
  if (kind === "privacy") return <section className="policy-layout section-pad"><nav><a href="#collect">What we collect</a><a href="#use">How we use it</a><a href="#share">When we share</a><a href="#choice">Your choices</a><a href="#accessibility">Accessibility</a><a href="#contact-policy">Contact</a></nav><article><section id="collect"><p className="eyebrow">Information</p><h2>What we collect</h2><p>Information you choose to provide may include your name, contact details, delivery address, order information and messages to reader care. Technical data may include device, browser and basic site-usage information.</p></section><section id="use"><p className="eyebrow">Purpose</p><h2>How we use it</h2><p>Information is used to provide the site, process and deliver orders, respond to questions, prevent misuse, understand site performance and send marketing only where permitted.</p></section><section id="share"><p className="eyebrow">Partners</p><h2>When we share</h2><p>Necessary details may be shared with payment, delivery, hosting and support providers acting on our behalf, or where disclosure is required by law. We do not sell personal information.</p></section><section id="choice"><p className="eyebrow">Control</p><h2>Your choices</h2><p>You may request access, correction or deletion where applicable, and unsubscribe from marketing at any time. Some records may be retained for legal, security or accounting reasons.</p></section><section id="accessibility"><p className="eyebrow">Inclusive access</p><h2>Accessibility</h2><p>We aim to keep Books Worldwide usable with keyboards, screen readers, zoom and reduced-motion preferences. Tell us if any part of the experience creates a barrier.</p></section><section id="contact-policy"><p className="eyebrow">Questions</p><h2>Contact us</h2><p>Email <a href="mailto:hello@booksworldwide.example">hello@booksworldwide.example</a> for privacy questions. This draft should be reviewed against the final commerce, analytics and payment setup before launch.</p></section></article></section>;
  if (kind === "terms") return <section className="policy-layout section-pad"><nav><a href="#orders">Orders</a><a href="#pricing">Pricing</a><a href="#content">Site content</a><a href="#liability">Liability</a></nav><article><section id="orders"><p className="eyebrow">Purchases</p><h2>Orders and availability</h2><p>An order is accepted when it is confirmed for fulfillment. Availability can change, and we may cancel and refund an order that cannot be supplied or that appears fraudulent.</p></section><section id="pricing"><p className="eyebrow">Checkout</p><h2>Prices and payment</h2><p>Prices are shown in US dollars unless stated otherwise. Shipping, tax and international duties may be added based on the delivery destination and are shown before payment where available.</p></section><section id="content"><p className="eyebrow">Ownership</p><h2>Site content</h2><p>The Books Worldwide name, site design and original copy may not be reused without permission. Book-cover rights remain with their respective publishers and creators.</p></section><section id="liability"><p className="eyebrow">Reasonable limits</p><h2>Use of the site</h2><p>The site is provided with reasonable care, but uninterrupted availability is not guaranteed. Nothing in these terms limits rights that cannot legally be limited.</p></section></article></section>;
  if (kind === "returns") return <section className="returns-layout section-pad"><div className="returns-callout"><p className="eyebrow">Reader care</p><h2>Start with a message.</h2><p>Contact us with your order reference, the book title and a photo if it arrived damaged or incorrect.</p><a className="button button-dark" href="/contact">Contact reader care <span>→</span></a></div><div className="returns-cards"><article><span>Damaged or incorrect</span><h3>Tell us promptly</h3><p>We will review replacement or refund options and provide the next instruction.</p></article><article><span>Changed your mind</span><h3>Keep it resale-ready</h3><p>Eligible books should be unread and in original condition. Return postage may apply.</p></article><article><span>Refund timing</span><h3>Back to the original method</h3><p>Approved refunds are sent to the original payment method after the return is checked.</p></article><article><span>Exceptions</span><h3>Some items differ</h3><p>Personalized, digital, final-sale or heavily used items may not be returnable.</p></article></div></section>;
  if (kind === "faq") return <section className="faq-layout section-pad"><div><p className="eyebrow">Reader questions</p><h2>Everything worth knowing before the next chapter.</h2></div><div className="faq-list">{[
    ["Do you deliver to every US state?", "Yes. Our core US network covers all 50 states, including Alaska and Hawaii."],
    ["Do you ship internationally?", "Selected international destinations are supported. Enter the delivery address at checkout to see current availability, timing and cost."],
    ["Can I open a book before adding it?", "Yes. Click any cover across the site to open its details, format, price and a short description."],
    ["Are the books new?", "Unless a product page says otherwise, listed books are offered as new copies in the stated format."],
    ["Can I place a bulk or gift order?", "Yes. Contact reader care with the title, quantity, destination and date you need it."],
    ["How quickly do orders leave?", "In-stock orders commonly dispatch within 48 hours. Exact timing depends on the title and delivery service."],
  ].map(([question, answer]) => <details key={question}><summary>{question}<span>＋</span></summary><p>{answer}</p></details>)}</div></section>;
  if (kind === "contact") return <section className="contact-layout section-pad"><div><p className="eyebrow">Reader care</p><h2>A real message deserves a real answer.</h2><p>For orders, recommendations, bulk buys, press or partnerships, send us a note. Typical response time is one business day.</p><a href="mailto:hello@booksworldwide.example">hello@booksworldwide.example</a><div className="contact-hours"><strong>Reader care hours</strong><span>Monday to Friday · 9am to 6pm ET</span></div></div><form onSubmit={(event) => { event.preventDefault(); window.alert("Thanks. Your message is ready to connect to the final email service."); }}><label>Name<input name="name" required /></label><label>Email<input name="email" type="email" required /></label><label>What can we help with?<select name="topic"><option>Book recommendation</option><option>Order support</option><option>Bulk or gift order</option><option>Press or partnership</option></select></label><label>Message<textarea name="message" rows={6} required /></label><button className="button button-dark" type="submit">Send message <span>→</span></button></form></section>;
  if (kind === "distribution") return <DistributionForm />;
  return null;
}

function DistributionPolicyContent({ kind }: { kind: PageKind }) {
  if (kind === "shipping") return <section className="content-split section-pad"><div><p className="eyebrow">Distribution coverage</p><h2>500+ retailer locations across all 50 states and Washington, DC.</h2></div><div><p>Our state-by-state network page shows the aggregate retailer-location coverage used to plan title outreach. Direct retailer contacts remain private.</p><a className="button button-dark" href="/network">Explore the network</a></div></section>;
  if (kind === "about") return <><section className="content-split section-pad"><div><p className="eyebrow">Why Books Worldwide</p><h2>We build the route between a book and its retail audience.</h2></div><div><p>Books Worldwide works with authors and publishers to review manuscripts, prepare selected titles for distribution, and coordinate focused outreach across suitable book retail channels.</p><p>Our job is not to send every title everywhere. We look at genre, audience, format, geography, and production readiness, then shape a distribution route that makes commercial sense.</p></div></section><section className="value-grid section-pad"><article><span>Read</span><h3>Selective review</h3><p>Every complete manuscript is considered for editorial fit and distribution readiness.</p></article><article><span>Reach</span><h3>National coverage</h3><p>Our retailer-location data reaches all 50 US states and Washington, DC.</p></article><article><span>Place</span><h3>Focused outreach</h3><p>Retailer contact is shaped around title fit rather than unfocused mass pitching.</p></article></section></>;
  if (kind === "privacy") return <section className="policy-layout section-pad"><nav><a href="#collect">What we collect</a><a href="#use">How we use it</a><a href="#retention">Retention</a><a href="#share">When we share</a><a href="#choice">Your choices</a><a href="#accessibility">Accessibility</a><a href="#privacy-contact">Contact</a></nav><article><section id="collect"><p className="eyebrow">Information</p><h2>What we collect</h2><p>Information you submit may include your name, email, phone number, manuscript, synopsis, genre, publication status, rights confirmation, and messages to our team. Basic technical and security logs may also be processed to operate and protect the website.</p></section><section id="use"><p className="eyebrow">Purpose</p><h2>How we use it</h2><p>We use submitted information to review distribution requests, evaluate title fit, respond to authors, operate the website, prevent misuse, and manage approved distribution work.</p></section><section id="retention"><p className="eyebrow">Manuscript files</p><h2>Rejected manuscripts are retained for 30 days.</h2><p>If our team rejects a manuscript, its stored file is scheduled for deletion within 30 days of rejection. Other records may be kept only as needed for communication, security, legal obligations, or an active distribution relationship.</p></section><section id="share"><p className="eyebrow">Limited access</p><h2>When we share</h2><p>Manuscripts and contact details are not published. Information may be shared only with service providers supporting review, hosting, communication, or approved distribution activity, subject to applicable obligations. We do not sell personal information.</p></section><section id="choice"><p className="eyebrow">Control</p><h2>Your choices</h2><p>You may ask to correct your contact information, withdraw a pending submission, or request deletion where applicable. Email <a href="mailto:info@booksworldwide.net">info@booksworldwide.net</a> with the manuscript title and submission email.</p></section><section id="accessibility"><p className="eyebrow">Inclusive access</p><h2>Accessibility</h2><p>We aim to keep Books Worldwide usable with keyboards, screen readers, zoom, and reduced-motion preferences.</p></section><section id="privacy-contact"><p className="eyebrow">Privacy questions</p><h2>Contact Books Worldwide</h2><p><a href="mailto:info@booksworldwide.net">info@booksworldwide.net</a><br />420 Lexington Ave #400<br />New York, NY 10170<br />United States</p></section></article></section>;
  if (kind === "terms") return <section className="policy-layout section-pad"><nav><a href="#submissions">Submissions</a><a href="#selection">Selection</a><a href="#placement">Placement</a><a href="#purchases">Inquiries</a><a href="#content">Site content</a><a href="#terms-contact">Contact</a></nav><article><section id="submissions"><p className="eyebrow">Rights</p><h2>Manuscript submissions</h2><p>You must be the author, rights holder, or authorized representative and have permission to submit the material for evaluation. Submitting a file for review does not transfer copyright or ownership to Books Worldwide.</p></section><section id="selection"><p className="eyebrow">Review</p><h2>No automatic acceptance</h2><p>Submission does not create a distribution agreement or guarantee selection. Commercial terms are confirmed separately in writing for approved work.</p></section><section id="placement"><p className="eyebrow">Retail channels</p><h2>No guaranteed placement</h2><p>Retail placement and availability depend on title fit, retailer acceptance, metadata, format, inventory, territory, and commercial readiness. Pricing can vary by channel.</p></section><section id="purchases"><p className="eyebrow">Title inquiries</p><h2>The website is inquiry only.</h2><p>Books Worldwide does not currently process checkout or payment on this website. Any title availability or purchase discussion begins as an inquiry and is confirmed separately.</p></section><section id="content"><p className="eyebrow">Ownership</p><h2>Site content</h2><p>The Books Worldwide name, original copy, and site design may not be reused without permission. Book-cover rights remain with their respective rights holders.</p></section><section id="terms-contact"><p className="eyebrow">Business details</p><h2>Books Worldwide</h2><p><a href="mailto:info@booksworldwide.net">info@booksworldwide.net</a><br />420 Lexington Ave #400<br />New York, NY 10170<br />United States</p></section></article></section>;
  if (kind === "returns") return <section className="returns-layout section-pad"><div className="returns-callout"><p className="eyebrow">Submission support</p><h2>Start with a direct message.</h2><p>Contact us with the author name, manuscript title, and the update or withdrawal you need.</p><a className="button button-dark" href="/contact">Contact the team</a></div><div className="returns-cards"><article><span>Pending submission</span><h3>Request an update</h3><p>Send the title and submission email so our team can locate the request.</p></article><article><span>Withdrawal</span><h3>Tell us in writing</h3><p>You may ask to withdraw a pending manuscript before an agreement is in place.</p></article><article><span>Distributed title</span><h3>Ask about availability</h3><p>Retail price, edition, and inventory can differ by channel and location.</p></article><article><span>Approved work</span><h3>Follow the agreement</h3><p>Active distribution matters are handled under the terms agreed for that title.</p></article></div></section>;
  if (kind === "faq") return <section className="faq-layout section-pad"><div><p className="eyebrow">Distribution questions</p><h2>What authors usually want to know.</h2></div><div className="faq-list">{[
    ["What does Books Worldwide do?", "We review manuscripts, prepare selected titles for distribution, and coordinate retailer outreach across suitable channels and territories."],
    ["Does submitting guarantee distribution?", "No. Every complete request is reviewed for editorial fit, audience, production readiness, and distribution potential."],
    ["What does the 500+ number mean?", "It represents 500 unique retailer-location records across all 50 states and Washington, DC in our internal outreach and distribution data."],
    ["Will my book go to every retailer?", "No. Outreach is title-specific, and final placement depends on retailer acceptance, format, inventory, territory, and commercial fit."],
    ["Can readers buy distributed titles through Books Worldwide?", "Selected titles can be supported through our channel. Availability and pricing are confirmed while direct checkout is being connected."],
    ["What files can I submit?", "The distribution request form accepts PDF, DOC, and DOCX manuscripts up to 25 MB."],
  ].map(([question, answer]) => <details key={question}><summary>{question}<span>＋</span></summary><p>{answer}</p></details>)}</div></section>;
  if (kind === "contact") return <section className="contact-layout section-pad"><div><p className="eyebrow">Distribution team</p><h2>A serious book deserves a direct answer.</h2><p>Contact us about a manuscript, approved title, channel availability, press inquiry, or distribution opportunity.</p><div className="contact-direct"><a href="mailto:info@booksworldwide.net">info@booksworldwide.net</a><address>420 Lexington Ave #400<br />New York, NY 10170<br />United States</address></div></div><ContactForm /></section>;
  if (kind === "distribution") return <DistributionForm />;
  return null;
}

void PolicyContent;

export function StorePage({ kind }: { kind: PageKind }) {
  const [selected, setSelected] = useState<StoreBook | null>(null);
  const [showBack, setShowBack] = useState(false);
  const [query, setQuery] = useState("");
  const copy = pageCopy[kind];
  const commerce = ["books", "fiction", "nonfiction", "romance", "childrens"].includes(kind);
  const pageBooks = useMemo(() => {
    if (kind === "books") return catalog;
    const category: Record<string, string> = { fiction: "Fiction", nonfiction: "Nonfiction", romance: "Romance", childrens: "Children's" };
    const exact = catalog.filter((book) => book.category === category[kind]);
    if (!exact.length) return catalog;
    // Smaller categories lead with their own titles, then the rest of the catalog.
    return exact.length >= 4 ? exact : [...exact, ...catalog.filter((book) => book.category !== category[kind])];
  }, [kind]);
  const filtered = pageBooks.filter((book) => `${book.title} ${book.category} ${book.format}`.toLowerCase().includes(query.toLowerCase()));
  const heroBooks = commerce ? pageBooks.slice(0, 4) : [catalog[2], catalog[10], catalog[13], catalog[15]];
  const open = (book: StoreBook) => { setShowBack(false); setSelected(book); };

  useEffect(() => { document.body.style.overflow = selected ? "hidden" : ""; return () => { document.body.style.overflow = ""; }; }, [selected]);
  return <main><StoreHeader /><section className={`inner-hero ${copy.color}`}><div><p className="eyebrow">{copy.eyebrow}</p><h1>{copy.title}</h1><p>{copy.lede}</p>{commerce ? <a className="button button-dark" href="#collection">View the catalog</a> : <a className="button button-dark" href="/distribution">Submit a manuscript</a>}</div><div className="inner-hero-books">{heroBooks.map((book, index) => <button key={book.id} style={{ "--inner-index": index } as React.CSSProperties} onClick={() => open(book)}><img src={frontCover(book)} alt={`${book.title} sample cover`} fetchPriority="high" decoding="async" /></button>)}</div></section>{commerce && <><section className="collection-tools section-pad" id="collection"><div><p className="eyebrow">Catalog showcase</p><h2>{kind === "books" ? "Sample editions from our catalog" : `${copy.eyebrow} showcase`}</h2></div><label>Find a sample title<input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Title or category" /></label></section><div className="inner-book-grid section-pad">{filtered.map((book) => <BookThumb key={book.id} book={book} onOpen={open} />)}</div><MovingShelf books={[...pageBooks, ...pageBooks]} onOpen={open} label="Catalog in motion" /><section className="portfolio-context section-pad"><div><p className="eyebrow">About this showcase</p><h2>These covers are sample editions.</h2></div><p>The titles on this page are original samples, created to show how our catalog presents a book. Client titles join the catalog as each distribution release is confirmed. Edition, retailer, territory, and inventory can affect availability and price.</p><a className="button button-dark" href="/contact">Ask about distribution</a></section></>}
    {!commerce && <DistributionPolicyContent kind={kind} />}
    <section className="continue-reading section-pad"><div><p className="eyebrow">Sample editions</p><h2>A catalog across categories.</h2></div><MovingShelf books={[...catalog.slice(4, 14), ...catalog.slice(14, 20)]} onOpen={open} label="Sample editions from our catalog" /></section><StoreFooter onOpen={open} />
    {selected && <div className="overlay detail-overlay" role="dialog" aria-modal="true" aria-label={`${selected.title} details`}><button className="overlay-dismiss" onClick={() => setSelected(null)} aria-label="Close book details" /><article className="book-modal distribution-title-modal"><button className="modal-close" onClick={() => setSelected(null)} aria-label="Close">×</button><div className="modal-cover-wrap"><div className="book-cover-image book-cover-image-large"><img src={showBack ? backCover(selected) : frontCover(selected)} alt={`${selected.title} sample ${showBack ? "back" : "front"} cover`} /></div><button className="cover-flip" type="button" onClick={() => setShowBack((current) => !current)} aria-pressed={showBack}>{showBack ? "View front cover" : "View back cover"}</button></div><div className="modal-copy"><p className="eyebrow">Sample edition · {selected.category}</p><h2>{selected.title}</h2><p className="modal-author">{selected.tagline}</p><p>{selected.blurb}</p><div className="channel-price"><span>Shown as</span><strong>{selected.format}</strong></div><p>This is an original sample edition, shown to illustrate how our catalog presents a title. It is not a title for sale.</p><a className="button button-dark" href="/distribution">Submit your manuscript</a></div></article></div>}</main>;
}
