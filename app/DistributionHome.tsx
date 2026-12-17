"use client";

import { useEffect, useRef, useState } from "react";
import { backCover, bookBySlug, bookRender, frontCover, type SampleBook } from "../lib/catalog";
import { SiteFooter, SiteHeader } from "./SiteChrome";

const heroSlides = [
  {
    eyebrow: "National distribution for independent authors",
    title: "Your book, moving through the right channels.",
    copy: "Books Worldwide reviews manuscripts, prepares selected titles for distribution, and coordinates retailer outreach across the United States.",
    tone: "distribution-coral",
    covers: [bookRender("the-orchard-at-number-nine", "front"), bookRender("harbor-of-borrowed-light", "front"), bookRender("letters-to-a-northern-town", "back")],
  },
  {
    eyebrow: "From manuscript to market",
    title: "A clearer route from author to reader.",
    copy: "We assess title fit, organize the information retailers need, and build a focused distribution path for each selected book.",
    tone: "distribution-blue",
    covers: [bookRender("bread-stone-and-weather", "front"), bookRender("a-kitchen-of-many-rivers", "front"), bookRender("notes-from-the-tide-line", "back")],
  },
  {
    eyebrow: "Coverage across every US state",
    title: "Local shelves. National reach.",
    copy: "Our outreach and distribution network represents independent bookstores, high-visibility retailers, and regional book channels in all 50 states and Washington, DC.",
    tone: "distribution-gold",
    covers: [bookRender("pip-and-the-paper-kite", "front"), bookRender("the-fox-who-counted-stars", "front"), bookRender("seven-bridges-to-morning", "fore")],
  },
];

const runway: [string, string][] = [
  ["the-slow-garden-almanac", "/nonfiction"], ["small-hours-wide-rivers", "/fiction"], ["the-copper-moon-atlas", "/fiction"],
  ["iron-roads-open-sky", "/nonfiction"], ["the-winter-orchestra", "/fiction"], ["the-honey-ledger", "/nonfiction"],
  ["milos-marvelous-umbrella", "/childrens"], ["a-ferry-called-tomorrow", "/fiction"], ["a-kitchen-of-many-rivers", "/nonfiction"],
];
const genreRunwayBooks = runway.map(([slug, href]) => ({ title: bookBySlug(slug).title, image: frontCover({ slug }), href }));

function GenreRail({ reverse = false }: { reverse?: boolean }) {
  const books = reverse ? [...genreRunwayBooks].reverse() : genreRunwayBooks;
  return (
    <div className={reverse ? "genre-rail genre-rail-reverse" : "genre-rail"}>
      <div className="genre-rail-track">
        {Array.from({ length: 4 }, (_, copyIndex) => (
          <div className="genre-rail-set" aria-hidden={copyIndex === 0 ? undefined : true} key={`genre-set-${reverse}-${copyIndex}`}>
            {books.map((book) => (
              <a href={book.href} tabIndex={copyIndex === 0 ? 0 : -1} key={`${copyIndex}-${book.title}`}>
                <img src={book.image} alt={copyIndex === 0 ? `${book.title} sample cover` : ""} loading="lazy" decoding="async" />
              </a>
            ))}
          </div>
        ))}
      </div>
    </div>
  );
}

const showcaseTitles = [
  "harbor-of-borrowed-light", "the-slow-garden-almanac", "iron-roads-open-sky",
  "the-ninth-lamplight", "the-fox-who-counted-stars", "meet-me-at-juniper-street",
].map(bookBySlug);

export function DistributionHome() {
  const [slide, setSlide] = useState(0);
  const [selectedTitle, setSelectedTitle] = useState<SampleBook | null>(null);
  const [showBack, setShowBack] = useState(false);
  const openTitle = (book: SampleBook) => { setShowBack(false); setSelectedTitle(book); };
  const slideTrack = useRef<HTMLDivElement>(null);
  const metric = useRef<HTMLElement>(null);
  const animatedSlide = useRef(slide);

  useEffect(() => {
    const timer = window.setInterval(() => setSlide((current) => (current + 1) % heroSlides.length), 4700);
    return () => window.clearInterval(timer);
  }, []);

  useEffect(() => {
    document.body.style.overflow = selectedTitle ? "hidden" : "";
    return () => { document.body.style.overflow = ""; };
  }, [selectedTitle]);

  useEffect(() => {
    if (animatedSlide.current === slide) return;
    animatedSlide.current = slide;
    let cancelled = false;
    import("jquery").then(({ default: $ }) => {
      if (cancelled || !slideTrack.current) return;
      const slides = $(slideTrack.current).children(".distribution-hero-slide");
      slides.stop(true, true).hide().attr("aria-hidden", "true");
      slides.eq(slide).stop(true, true).fadeIn(560).css("display", "grid").attr("aria-hidden", "false");
    });
    return () => { cancelled = true; };
  }, [slide]);

  useEffect(() => {
    let cancelled = false;
    import("jquery").then(({ default: $ }) => {
      if (cancelled || !metric.current) return;
      const counter = { value: 0 };
      $(counter).animate({ value: 500 }, {
        duration: 1300,
        easing: "swing",
        step(value) { if (metric.current) metric.current.textContent = `${Math.ceil(Number(value))}+`; },
        complete() { if (metric.current) metric.current.textContent = "500+"; },
      });
    });
    return () => { cancelled = true; };
  }, []);

  return (
    <main className="distribution-home">
      <a className="skip-link" href="#main-content">Skip to main content</a>
      <SiteHeader />

      <section className="distribution-hero" aria-label="Books Worldwide distribution services">
        <div ref={slideTrack} className="distribution-hero-track">
          {heroSlides.map((item, index) => (
            <article className={`distribution-hero-slide ${item.tone}`} key={item.title} aria-hidden={index !== slide}>
              <div className="distribution-hero-copy">
                <p className="eyebrow">{item.eyebrow}</p>
                <h1>{item.title}</h1>
                <p>{item.copy}</p>
                <div className="hero-proof-inline"><strong>500+</strong><span>retailer locations</span><b>50 states + DC</b></div>
                <div className="hero-actions">
                  <a className="button button-dark" href="/distribution">Submit your manuscript</a>
                  <a className="text-link" href="/network">Explore our reach</a>
                </div>
              </div>
              <div className="distribution-hero-art" aria-label="Book cover showcase">
                {item.covers.map((cover, coverIndex) => <img key={cover} className={`distribution-cover distribution-cover-3d distribution-cover-${coverIndex + 1}`} src={cover} alt="" loading={index === 0 ? "eager" : "lazy"} fetchPriority={index === 0 ? "high" : "low"} decoding="async" />)}
                <span className="network-stamp"><strong>50</strong><span>states + DC</span></span>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="network-proof" id="main-content">
        <div className="network-proof-number"><strong ref={metric}>500+</strong><span>retailer locations</span></div>
        <div className="network-proof-copy">
          <p className="eyebrow">A distribution network built for reach</p>
          <h2>One submission. Hundreds of possible retail destinations.</h2>
          <p>Our network data covers 500 unique bookstore and retailer locations across every US state and Washington, DC. We keep direct retailer contacts private and build title-specific outreach around fit, geography, and availability.</p>
          <a className="button button-light" href="/network">See state-by-state coverage</a>
        </div>
      </section>

      <section className="distributed-titles section-pad" id="distributed-titles">
        <div className="section-heading">
          <div><p className="eyebrow">Catalog showcase</p><h2>How a title looks in our catalog.</h2></div>
          <p>These original sample editions show how Books Worldwide presents a book, front and back. Client titles are added as each distribution release is confirmed.</p>
        </div>
        <div className="distributed-title-grid">
          {showcaseTitles.map((book) => <button key={book.slug} onClick={() => openTitle(book)}>
            <span className="distributed-title-cover distributed-title-cover-3d"><img className="title-render-front" src={bookRender(book.slug, "front")} alt={`${book.title} sample edition, front view`} loading="lazy" decoding="async" /><img className="title-render-back" src={bookRender(book.slug, "back")} alt="" loading="lazy" decoding="async" /></span>
            <span className="distributed-title-copy"><small>{book.category}</small><strong>{book.title}</strong><em>Sample edition · {book.format}</em><b>View sample</b></span>
          </button>)}
        </div>
        <div className="distributed-title-note"><span>About this showcase</span><p>The covers above are original samples, not titles for sale. When a client release is confirmed, the title joins this catalog with its own cover and channel details.</p><a className="text-link" href="/contact">Ask about distribution</a></div>
      </section>

      <section className="distribution-process section-pad" id="process">
        <div className="section-heading">
          <div><p className="eyebrow">How distribution starts</p><h2>A serious path from manuscript to market.</h2></div>
          <p>Every title follows a selective review and preparation process before retailer outreach begins.</p>
        </div>
        <div className="process-grid">
          <article><span>Read</span><h3>Manuscript review</h3><p>Our team evaluates editorial fit, audience, production readiness, and commercial positioning.</p></article>
          <article><span>Shape</span><h3>Distribution planning</h3><p>Selected books receive a practical plan built around genre, reader profile, format, and territory.</p></article>
          <article><span>Prepare</span><h3>Retailer-ready information</h3><p>We organize the title details and supporting material required for professional outreach.</p></article>
          <article><span>Place</span><h3>Channel outreach</h3><p>We coordinate targeted outreach across suitable independent, regional, and high-visibility retail channels.</p></article>
        </div>
      </section>

      <section className="coverage-preview">
        <div className="coverage-map-art"><img src="/worldwide-delivery-map.webp" alt="Illustrated map representing Books Worldwide distribution reach" loading="lazy" decoding="async" /></div>
        <div className="coverage-preview-copy">
          <p className="eyebrow">US-first distribution coverage</p>
          <h2>Every state is on the map.</h2>
          <p>From Alaska to Florida and California to Maine, our retailer-location data reaches all 50 states, with Washington, DC included as a dedicated market.</p>
          <div className="coverage-quick-stats"><span><strong>50</strong> states</span><span><strong>51</strong> markets including DC</span><span><strong>500</strong> unique locations</span></div>
          <a className="button button-dark" href="/network#states">View every state</a>
        </div>
      </section>

      <section className="channel-section section-pad" id="channels">
        <div className="section-heading">
          <div><p className="eyebrow">Distribution pathways</p><h2>Different books need different doors.</h2></div>
          <p>We do not publish direct retailer contacts. We use the network internally to shape focused title outreach.</p>
        </div>
        <div className="channel-grid">
          <article><strong>Independent bookstores</strong><p>Community-centered stores with distinct readers, local knowledge, and carefully chosen shelves.</p><span>Local market fit</span></article>
          <article><strong>High-visibility retailers</strong><p>Recognizable retail destinations considered when a title has the positioning and readiness to compete.</p><span>Selective outreach</span></article>
          <article><strong>Regional book channels</strong><p>State and region-specific opportunities designed around subject, audience, and geographic relevance.</p><span>Territory strategy</span></article>
          <article><strong>Specialty retail</strong><p>Focused destinations for books with a strong genre, cultural, educational, or community connection.</p><span>Audience alignment</span></article>
        </div>
      </section>

      <section className="genre-runway" id="genres" aria-label="Distribution across book categories">
        <div className="genre-runway-copy">
          <p className="eyebrow">Across Every Category</p>
          <h2>Every story deserves <em>the right route.</em></h2>
          <p>Literary fiction, nonfiction, children&rsquo;s books, romance, history, and culture each reach the market differently. We shape distribution around the title, audience, and channel fit.</p>
          <div className="genre-link-grid" aria-label="Explore book categories">
            <a href="/fiction"><span>01</span><strong>Fiction</strong></a>
            <a href="/nonfiction"><span>02</span><strong>Nonfiction</strong></a>
            <a href="/childrens"><span>03</span><strong>Young Readers</strong></a>
            <a href="/romance"><span>04</span><strong>Romance</strong></a>
          </div>
          <div className="genre-proof-strip">
            <span><strong>500+</strong> retailer locations</span>
            <span><strong>50</strong> states + DC</span>
          </div>
        </div>
        <div className="genre-runway-stage">
          <div className="genre-stage-kicker"><span>Genre-led distribution</span><span>Title by title</span></div>
          <div className="genre-stage-wordmark" aria-hidden="true"><span>EVERY</span><span>GENRE</span></div>
          <div className="genre-rails">
            <GenreRail />
            <GenreRail reverse />
          </div>
          <div className="genre-stage-footer"><span>Built around reader fit</span><a href="/books">Explore the catalog</a></div>
        </div>
      </section>

      <section className="distribution-final-cta section-pad">
        <p className="eyebrow">Ready for review?</p>
        <h2>Let us see where your book can go.</h2>
        <p>Submit your manuscript, contact details, and a short description. Our team will review the complete request and contact selected authors directly.</p>
        <a className="button button-light" href="/distribution">Start a distribution request</a>
      </section>

      <SiteFooter />
      {selectedTitle && <div className="overlay detail-overlay" role="dialog" aria-modal="true" aria-label={`${selectedTitle.title} sample edition`}>
        <button className="overlay-dismiss" onClick={() => setSelectedTitle(null)} aria-label="Close title details" />
        <article className="book-modal distribution-title-modal">
          <button className="modal-close" onClick={() => setSelectedTitle(null)} aria-label="Close">×</button>
          <div className="modal-cover-wrap"><div className="book-cover-image book-cover-image-large"><img src={showBack ? backCover(selectedTitle) : frontCover(selectedTitle)} alt={`${selectedTitle.title} sample ${showBack ? "back" : "front"} cover`} /></div><button className="cover-flip" type="button" onClick={() => setShowBack((current) => !current)} aria-pressed={showBack}>{showBack ? "View front cover" : "View back cover"}</button></div>
          <div className="modal-copy"><p className="eyebrow">Sample edition · {selectedTitle.category}</p><h2>{selectedTitle.title}</h2><p className="modal-author">{selectedTitle.tagline}</p><p>{selectedTitle.blurb}</p><div className="channel-price"><span>Shown as</span><strong>{selectedTitle.format}</strong></div><a className="button button-dark" href="/distribution">Submit your manuscript</a><small className="modal-availability-note">This is an original sample edition, shown to illustrate how our catalog presents a title. It is not a title for sale.</small></div>
        </article>
      </div>}
    </main>
  );
}
