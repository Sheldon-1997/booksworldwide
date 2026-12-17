import type { Metadata } from "next";

export const SITE_ORIGIN = "https://www.booksworldwide.net";

// One public-route inventory keeps canonicals, social previews and the sitemap aligned.
export const publicPages = {
  "/": {
    title: "Books Worldwide | Book Distribution Across 500+ Retail Locations",
    description: "Book distribution for authors and publishers. Submit your manuscript for review and explore retail coverage across all 50 US states and Washington, DC.",
    label: "Home",
    type: "WebPage",
  },
  "/about": {
    title: "About Our Book Distribution Team | Books Worldwide",
    description: "Meet Books Worldwide, a New York book distribution team helping authors and publishers assess manuscript readiness and reach suitable retail audiences.",
    label: "About Books Worldwide",
    type: "AboutPage",
  },
  "/books": {
    title: "Book Catalog Showcase | Books Worldwide",
    description: "Browse sample editions that show how Books Worldwide presents titles across genres, then ask our team about distribution, editions and title availability.",
    label: "Catalog Showcase",
    type: "CollectionPage",
  },
  "/childrens": {
    title: "Children's Book Distribution | Books Worldwide",
    description: "Explore sample children's editions in our catalog showcase. Books Worldwide reviews books for young readers and plans outreach around audience and title fit.",
    label: "Children's Books",
    type: "CollectionPage",
  },
  "/contact": {
    title: "Contact Our Distribution Team | Books Worldwide",
    description: "Contact Books Worldwide in New York about manuscript review, book distribution or title availability. Email info@booksworldwide.net or send an inquiry.",
    label: "Contact",
    type: "ContactPage",
  },
  "/distribution": {
    title: "Submit a Manuscript for Distribution | Books Worldwide",
    description: "Submit your manuscript to Books Worldwide for distribution review. Share your book, genre and contact details so our team can assess fit and readiness.",
    label: "For Authors",
    type: "WebPage",
  },
  "/faq": {
    title: "Book Distribution & Manuscript FAQs | Books Worldwide",
    description: "Answers to questions about manuscript submissions, book distribution, retail placement, review and title inquiries at Books Worldwide.",
    label: "Distribution FAQs",
    type: "WebPage",
  },
  "/fiction": {
    title: "Fiction Book Distribution | Books Worldwide",
    description: "Browse sample fiction editions in the Books Worldwide catalog showcase and ask our team about retail channels, editions and availability.",
    label: "Fiction",
    type: "CollectionPage",
  },
  "/network": {
    title: "US Book Distribution Network | Books Worldwide",
    description: "Explore Books Worldwide's distribution coverage across 500 retailer locations in all 50 US states and Washington, DC, with state-by-state location counts.",
    label: "Distribution Network",
    type: "WebPage",
  },
  "/nonfiction": {
    title: "Nonfiction Book Distribution | Books Worldwide",
    description: "Explore sample nonfiction editions in the Books Worldwide catalog showcase, including history, culture and nature. Ask about title availability and retail channels.",
    label: "Nonfiction",
    type: "CollectionPage",
  },
  "/privacy": {
    title: "Privacy & Manuscript Data Policy | Books Worldwide",
    description: "Read how Books Worldwide handles author contact details, manuscript files and inquiries, including rejected-file retention and privacy contact information.",
    label: "Privacy Policy",
    type: "WebPage",
  },
  "/returns": {
    title: "Manuscript & Submission Support | Books Worldwide",
    description: "Get help with a Books Worldwide manuscript submission, request an update or withdrawal, or contact our team about a distributed title.",
    label: "Submission Support",
    type: "WebPage",
  },
  "/romance": {
    title: "Romance Book Distribution | Books Worldwide",
    description: "Browse sample romance editions in the Books Worldwide catalog showcase and contact our team about channel availability and editions.",
    label: "Romance",
    type: "CollectionPage",
  },
  "/terms": {
    title: "Distribution & Website Terms | Books Worldwide",
    description: "Read Books Worldwide's terms for manuscript submission, author rights, selective distribution review, retail placement and inquiry-only website services.",
    label: "Terms",
    type: "WebPage",
  },
} as const;

export type PublicPath = keyof typeof publicPages;

export function pageMetadata(path: PublicPath): Metadata {
  const { title, description } = publicPages[path];
  const url = `${SITE_ORIGIN}${path}`;
  return {
    title,
    description,
    alternates: { canonical: url },
    robots: { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1, "max-video-preview": -1 } },
    openGraph: {
      title, description, url, type: "website", siteName: "Books Worldwide", locale: "en_US",
      images: [{ url: `${SITE_ORIGIN}/og-distribution.jpg`, width: 1536, height: 1024, alt: "Books Worldwide national book distribution network" }],
    },
    twitter: { card: "summary_large_image", title, description, images: [`${SITE_ORIGIN}/og-distribution.jpg`] },
  };
}

export const businessSchema = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": `${SITE_ORIGIN}/#organization`,
      name: "Books Worldwide",
      url: `${SITE_ORIGIN}/`,
      description: "Book distribution and manuscript review for authors and publishers.",
      email: "info@booksworldwide.net",
      address: { "@type": "PostalAddress", streetAddress: "420 Lexington Ave #400", addressLocality: "New York", addressRegion: "NY", postalCode: "10170", addressCountry: "US" },
      contactPoint: { "@type": "ContactPoint", contactType: "Author and distribution inquiries", email: "info@booksworldwide.net", availableLanguage: "English" },
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_ORIGIN}/#website`,
      name: "Books Worldwide",
      url: `${SITE_ORIGIN}/`,
      publisher: { "@id": `${SITE_ORIGIN}/#organization` },
      inLanguage: "en-US",
    },
  ],
};
