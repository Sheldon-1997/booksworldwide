"use client";

import { useMemo, useState } from "react";
import { SiteFooter, SiteHeader } from "./SiteChrome";

type CoverageEntry = { code: string; name: string; locations: number; region: "Northeast" | "South" | "Midwest" | "West" };

const stateCoverage: CoverageEntry[] = [
  { code: "AK", name: "Alaska", locations: 9, region: "West" }, { code: "AL", name: "Alabama", locations: 8, region: "South" },
  { code: "AR", name: "Arkansas", locations: 8, region: "South" }, { code: "AZ", name: "Arizona", locations: 14, region: "West" },
  { code: "CA", name: "California", locations: 22, region: "West" }, { code: "CO", name: "Colorado", locations: 8, region: "West" },
  { code: "CT", name: "Connecticut", locations: 9, region: "Northeast" }, { code: "DC", name: "Washington, DC", locations: 10, region: "South" },
  { code: "DE", name: "Delaware", locations: 8, region: "South" }, { code: "FL", name: "Florida", locations: 9, region: "South" },
  { code: "GA", name: "Georgia", locations: 10, region: "South" }, { code: "HI", name: "Hawaii", locations: 4, region: "West" },
  { code: "IA", name: "Iowa", locations: 11, region: "Midwest" }, { code: "ID", name: "Idaho", locations: 8, region: "West" },
  { code: "IL", name: "Illinois", locations: 15, region: "Midwest" }, { code: "IN", name: "Indiana", locations: 12, region: "Midwest" },
  { code: "KS", name: "Kansas", locations: 10, region: "Midwest" }, { code: "KY", name: "Kentucky", locations: 12, region: "South" },
  { code: "LA", name: "Louisiana", locations: 8, region: "South" }, { code: "MA", name: "Massachusetts", locations: 11, region: "Northeast" },
  { code: "MD", name: "Maryland", locations: 8, region: "South" }, { code: "ME", name: "Maine", locations: 8, region: "Northeast" },
  { code: "MI", name: "Michigan", locations: 8, region: "Midwest" }, { code: "MN", name: "Minnesota", locations: 13, region: "Midwest" },
  { code: "MO", name: "Missouri", locations: 12, region: "Midwest" }, { code: "MS", name: "Mississippi", locations: 9, region: "South" },
  { code: "MT", name: "Montana", locations: 8, region: "West" }, { code: "NC", name: "North Carolina", locations: 10, region: "South" },
  { code: "ND", name: "North Dakota", locations: 7, region: "Midwest" }, { code: "NE", name: "Nebraska", locations: 9, region: "Midwest" },
  { code: "NH", name: "New Hampshire", locations: 8, region: "Northeast" }, { code: "NJ", name: "New Jersey", locations: 8, region: "Northeast" },
  { code: "NM", name: "New Mexico", locations: 8, region: "West" }, { code: "NV", name: "Nevada", locations: 8, region: "West" },
  { code: "NY", name: "New York", locations: 12, region: "Northeast" }, { code: "OH", name: "Ohio", locations: 13, region: "Midwest" },
  { code: "OK", name: "Oklahoma", locations: 11, region: "South" }, { code: "OR", name: "Oregon", locations: 9, region: "West" },
  { code: "PA", name: "Pennsylvania", locations: 12, region: "Northeast" }, { code: "RI", name: "Rhode Island", locations: 8, region: "Northeast" },
  { code: "SC", name: "South Carolina", locations: 8, region: "South" }, { code: "SD", name: "South Dakota", locations: 4, region: "Midwest" },
  { code: "TN", name: "Tennessee", locations: 9, region: "South" }, { code: "TX", name: "Texas", locations: 17, region: "South" },
  { code: "UT", name: "Utah", locations: 10, region: "West" }, { code: "VA", name: "Virginia", locations: 8, region: "South" },
  { code: "VT", name: "Vermont", locations: 8, region: "Northeast" }, { code: "WA", name: "Washington", locations: 13, region: "West" },
  { code: "WI", name: "Wisconsin", locations: 12, region: "Midwest" }, { code: "WV", name: "West Virginia", locations: 8, region: "South" },
  { code: "WY", name: "Wyoming", locations: 8, region: "West" },
];

const regions = ["All", "Northeast", "South", "Midwest", "West"] as const;

export function NetworkPage() {
  const [region, setRegion] = useState<(typeof regions)[number]>("All");
  const [query, setQuery] = useState("");
  const filtered = useMemo(() => stateCoverage.filter((entry) => {
    const term = query.trim().toLowerCase();
    return (region === "All" || entry.region === region) && (!term || `${entry.name} ${entry.code}`.toLowerCase().includes(term));
  }), [query, region]);

  return (
    <main className="network-page">
      <SiteHeader />
      <section className="network-hero">
        <div className="network-hero-copy">
          <p className="eyebrow">Books Worldwide distribution network</p>
          <h1><span>500+</span> retailer locations across the United States.</h1>
          <p>Our network data represents independent bookstores, regional retailers, specialty channels, and high-visibility book destinations in every US state and Washington, DC.</p>
          <div className="hero-actions"><a className="button button-dark" href="/distribution">Submit a manuscript</a><a className="text-link" href="#states">Browse state coverage</a></div>
        </div>
        <div className="network-hero-metrics">
          <article><strong>500</strong><span>unique retailer-location records</span></article>
          <article><strong>50</strong><span>US states represented</span></article>
          <article><strong>+ DC</strong><span>Washington, DC included</span></article>
          <p>Retailer identities and direct contact details remain private to protect our working network and outreach process.</p>
        </div>
      </section>
      <section className="network-map-section">
        <div className="network-map-copy"><p className="eyebrow">Coast to coast</p><h2>Coverage shaped around the book.</h2><p>A title may be relevant nationally, regionally, or in a small number of specialist markets. Our team uses location data to focus outreach where subject, genre, audience, and territory align.</p></div>
        <div className="network-map-visual"><img src="/worldwide-delivery-map.webp" alt="Illustrated distribution coverage map" loading="lazy" decoding="async" /><span>US-first<br />retail reach</span></div>
      </section>
      <section className="state-directory section-pad" id="states">
        <div className="state-directory-heading"><div><p className="eyebrow">State-by-state coverage</p><h2>Explore all 51 US markets.</h2></div><p>The location counts below come from the supplied 500-row retailer dataset. No direct contacts are published.</p></div>
        <div className="state-tools">
          <div className="region-tabs" aria-label="Filter states by region">{regions.map((item) => <button key={item} className={region === item ? "active" : ""} onClick={() => setRegion(item)}>{item}</button>)}</div>
          <label>Find a state<input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Name or abbreviation" /></label>
        </div>
        <div className="state-card-grid">{filtered.map((entry) => <article key={entry.code}><span>{entry.code}</span><div><strong>{entry.name}</strong><small>{entry.region}</small></div><b>{entry.locations}<em> locations</em></b></article>)}</div>
        {filtered.length === 0 && <p className="network-empty">No matching state. Try another name or region.</p>}
      </section>
      <section className="network-qualification section-pad">
        <div><p className="eyebrow">What the number means</p><h2>Reach is real. Placement is selective.</h2></div>
        <div><p>The 500+ figure describes the retailer locations represented in our internal outreach and distribution data. It does not mean every title is submitted to every location or guaranteed shelf placement.</p><p>Each placement depends on title fit, retailer acceptance, metadata, format, inventory, territory, and commercial readiness. That selectivity protects authors and retailers from unfocused outreach.</p></div>
      </section>
      <section className="distribution-final-cta section-pad"><p className="eyebrow">Bring us the book</p><h2>We will build the route.</h2><p>Submit a complete manuscript and a short description for distribution review.</p><a className="button button-light" href="/distribution">Submit your manuscript</a></section>
      <SiteFooter />
    </main>
  );
}
