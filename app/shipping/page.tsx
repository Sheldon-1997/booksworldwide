"use client";

import { useEffect } from "react";

// The old delivery page now lives on the network page.
export default function Page() {
  useEffect(() => { window.location.replace("/network"); }, []);
  return <main style={{ padding: "80px 24px", textAlign: "center" }}><p>This page has moved. <a href="/network">Open the distribution network</a>.</p></main>;
}
