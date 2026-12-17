import { publicPages, SITE_ORIGIN, type PublicPath } from "../lib/seo";

export function JsonLd({ data }: { data: unknown }) {
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replace(/</g, "\\u003c") }} />;
}

export function PageSchema({ path }: { path: PublicPath }) {
  const page = publicPages[path];
  const url = `${SITE_ORIGIN}${path}`;
  const graph: Record<string, unknown>[] = [{
    "@type": page.type,
    "@id": `${url}#webpage`,
    url,
    name: page.title,
    description: page.description,
    inLanguage: "en-US",
    isPartOf: { "@id": `${SITE_ORIGIN}/#website` },
    about: { "@id": `${SITE_ORIGIN}/#organization` },
    ...(path !== "/" && { breadcrumb: { "@id": `${url}#breadcrumb` } }),
  }];
  if (path !== "/") graph.push({
    "@type": "BreadcrumbList",
    "@id": `${url}#breadcrumb`,
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Books Worldwide", item: `${SITE_ORIGIN}/` },
      { "@type": "ListItem", position: 2, name: page.label, item: url },
    ],
  });
  if (path === "/distribution") graph.push({
    "@type": "Service",
    "@id": `${url}#service`,
    name: "Book distribution and manuscript review",
    serviceType: "Book distribution",
    url,
    provider: { "@id": `${SITE_ORIGIN}/#organization` },
    areaServed: { "@type": "Country", name: "United States" },
    description: "Selective manuscript review and title-specific distribution outreach. Submission does not guarantee acceptance or retail placement.",
  });
  return <JsonLd data={{ "@context": "https://schema.org", "@graph": graph }} />;
}
