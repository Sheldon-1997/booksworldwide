"use client";

/* eslint-disable @next/next/no-html-link-for-pages */

import { useEffect, useRef, useState } from "react";
import { bookBySlug, frontCover } from "../lib/catalog";

const footerCovers = [
  "small-hours-wide-rivers", "bread-stone-and-weather", "pip-and-the-paper-kite", "the-last-dance-in-saffron",
  "field-guide-to-quiet-places", "paper-boats-on-mill-street", "the-copper-moon-atlas", "blue-hour-postcards",
].map((slug) => ({ src: frontCover({ slug }), title: bookBySlug(slug).title }));

function FooterBookMarquee() {
  const shellRef = useRef<HTMLDivElement>(null);
  const trackRef = useRef<HTMLDivElement>(null);
  const sequenceRef = useRef<HTMLDivElement>(null);
  const [copies, setCopies] = useState(4);

  useEffect(() => {
    const shell = shellRef.current;
    const track = trackRef.current;
    const sequence = sequenceRef.current;
    if (!shell || !track || !sequence) return;

    const updateMarquee = () => {
      const sequenceWidth = sequence.getBoundingClientRect().width;
      if (!sequenceWidth) return;
      track.style.setProperty("--footer-marquee-distance", `${sequenceWidth}px`);
      const requiredCopies = Math.max(4, Math.ceil(shell.clientWidth / sequenceWidth) + 2);
      setCopies((current) => current === requiredCopies ? current : requiredCopies);
    };

    const frame = window.requestAnimationFrame(updateMarquee);
    const observer = new ResizeObserver(updateMarquee);
    observer.observe(shell);
    observer.observe(sequence);
    return () => {
      window.cancelAnimationFrame(frame);
      observer.disconnect();
    };
  }, []);

  return (
    <div ref={shellRef} className="footer-book-marquee" aria-label="Book cover showcase">
      <div ref={trackRef}>
        {Array.from({ length: copies }, (_, copyIndex) => (
          <div
            ref={copyIndex === 0 ? sequenceRef : undefined}
            className="footer-marquee-set"
            aria-hidden={copyIndex === 0 ? undefined : true}
            key={`footer-set-${copyIndex}`}
          >
            {footerCovers.map((book) => (
              <span key={`${copyIndex}-${book.src}`}>
                <img src={book.src} alt={copyIndex === 0 ? `${book.title} sample cover` : ""} loading="lazy" decoding="async" />
              </span>
            ))}
          </div>
        ))}
      </div>
    </div>
  );
}

export function SiteHeader() {
  const [open, setOpen] = useState(false);

  return (
    <>
      <div className="announcement distribution-announcement">
        <span>Author-first book distribution</span><i>✦</i>
        <span>500+ retailer locations</span><i>✦</i>
        <span>All 50 states + Washington, DC</span>
      </div>
      <header className="site-header distribution-header">
        <div className="nav-shell">
          <button
            className="icon-button mobile-menu-button"
            onClick={() => setOpen((current) => !current)}
            aria-label="Toggle navigation"
            aria-expanded={open}
          >
            <span aria-hidden="true">{open ? "×" : "☰"}</span>
          </button>
          <a className="brand" href="/" aria-label="Books Worldwide home">
            <span>BOOKS</span><span className="brand-worldwide">WORLDWIDE</span>
          </a>
          <nav className={open ? "primary-nav primary-nav-open" : "primary-nav"} aria-label="Main navigation">
            <a href="/#process" onClick={() => setOpen(false)}>How It Works</a>
            <a href="/network" onClick={() => setOpen(false)}>Distribution Network</a>
            <a href="/distribution" onClick={() => setOpen(false)}>For Authors</a>
            <a href="/about" onClick={() => setOpen(false)}>About</a>
            <a href="/faq" onClick={() => setOpen(false)}>FAQ</a>
            <a href="/contact" onClick={() => setOpen(false)}>Contact</a>
          </nav>
          <div className="header-actions">
            <a className="site-cta" href="/distribution"><span className="site-cta-desktop">Submit manuscript</span><span className="site-cta-mobile">Submit</span></a>
          </div>
        </div>
      </header>
    </>
  );
}

export function SiteFooter() {
  return (
    <footer className="complete-footer distribution-footer">
      <FooterBookMarquee />
      <div className="footer-main">
        <div className="footer-brand-block">
          <a className="brand brand-footer" href="/">
            <span>BOOKS</span><span className="brand-worldwide">WORLDWIDE</span>
          </a>
          <p>Manuscript review, retailer outreach, and coordinated book distribution across the United States.</p>
          <div className="footer-contact-details">
            <a href="mailto:info@booksworldwide.net">info@booksworldwide.net</a>
            <address>420 Lexington Ave #400<br />New York, NY 10170<br />United States</address>
          </div>
          <a className="footer-newsletter-link" href="/distribution">Start a distribution request <span>→</span></a>
        </div>
        <div className="footer-links expanded-footer-links">
          <div><strong>Distribution</strong><a href="/network">Retail network</a><a href="/network#states">State coverage</a><a href="/#channels">Distribution channels</a><a href="/#process">How It Works</a></div>
          <div><strong>For Authors</strong><a href="/distribution">Submit manuscript</a><a href="/faq">Review criteria</a><a href="/fiction">Fiction</a><a href="/nonfiction">Nonfiction</a></div>
          <div><strong>Company</strong><a href="/about">About Books Worldwide</a><a href="/contact">Contact</a><a href="/faq">FAQ</a></div>
          <div><strong>Legal</strong><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/privacy#accessibility">Accessibility</a></div>
        </div>
      </div>
      <div className="footer-bottom">
        <span>© 2026 Books Worldwide</span>
        <span>Retail placement varies by title and retailer acceptance.</span>
        <span>Title availability and retail pricing vary by channel.</span>
      </div>
    </footer>
  );
}
