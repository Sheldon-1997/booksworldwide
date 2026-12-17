import type { Metadata } from "next";
import localFont from "next/font/local";
import "./globals.css";
import { businessSchema } from "../lib/seo";
import { JsonLd } from "./PageSchema";

// Both typefaces are served from this site, so a build never depends on an outside font host.
const sans = localFont({
  src: [{ path: "./fonts/libre-franklin-latin-wght-normal.woff2", weight: "100 900", style: "normal" }],
  variable: "--font-sans",
  display: "swap",
  fallback: ["Arial", "sans-serif"],
});

const serif = localFont({
  src: [{ path: "./fonts/bodoni-moda-latin-wght-normal.woff2", weight: "400 900", style: "normal" }],
  variable: "--font-serif",
  display: "swap",
  fallback: ["Georgia", "serif"],
});

const description =
  "Author-first manuscript review and book distribution across 500+ retailer locations in all 50 US states and Washington, DC.";

export const metadata: Metadata = {
  metadataBase: new URL("https://www.booksworldwide.net"),
  title: "Books Worldwide | National Book Distribution",
  description,
  icons: {
    icon: "/favicon.svg",
    shortcut: "/favicon.svg",
    apple: "/favicon.svg",
  },
  openGraph: {
    title: "Books Worldwide | National Book Distribution",
    description,
    type: "website",
    url: "https://www.booksworldwide.net",
    siteName: "Books Worldwide",
    images: [
      {
        url: "/og-distribution.jpg",
        width: 1536,
        height: 1024,
        alt: "Books Worldwide national book distribution network",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Books Worldwide | National Book Distribution",
    description,
    images: ["/og-distribution.jpg"],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${sans.variable} ${serif.variable}`}><JsonLd data={businessSchema} />{children}</body>
    </html>
  );
}
