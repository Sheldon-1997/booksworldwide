import type { NextConfig } from "next";

// The site is published as plain static files. Forms post to the small
// service in /server, which runs beside the site on the same domain.
const nextConfig: NextConfig = {
  output: "export",
  images: { unoptimized: true },
};

export default nextConfig;
