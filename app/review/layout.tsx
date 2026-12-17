import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Private Manuscript Review | Books Worldwide",
  robots: { index: false, follow: false, noarchive: true },
};

export default function ReviewLayout({ children }: { children: React.ReactNode }) {
  return children;
}
