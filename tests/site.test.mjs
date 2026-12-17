// Checks on the built site in dist/client. Run with: npm test
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import test from "node:test";

const root = new URL("../dist/client/", import.meta.url).pathname;
const pages = ["index", "about", "books", "childrens", "contact", "distribution", "faq", "fiction", "network", "nonfiction", "privacy", "returns", "romance", "terms", "review", "404"];
const read = (name) => readFileSync(join(root, name), "utf8");

function walk(folder, found = []) {
  for (const name of readdirSync(folder)) {
    const full = join(folder, name);
    if (statSync(full).isDirectory()) walk(full, found);
    else found.push(full);
  }
  return found;
}

const textFiles = walk(root).filter((file) => /\.(html|js|rsc|css|xml|txt|json)$/.test(file));
const allText = textFiles.map((file) => readFileSync(file, "utf8")).join("\n");

test("every page is exported", () => {
  for (const page of pages) assert.ok(existsSync(join(root, `${page}.html`)), `${page}.html is missing`);
});

test("the home page carries its headline and the manuscript call to action", () => {
  const html = read("index.html");
  assert.match(html, /Book Distribution Across 500\+ Retail Locations/i);
  assert.match(html, /Your book, moving through the right channels/i);
  assert.match(html, /Submit your manuscript/i);
});

test("only original sample covers are shown", () => {
  // Titles, names and file names from the earlier third-party cover set must never come back.
  const retired = [
    "Creation Lake", "Serviceberry", "Night Watchman", "Only Good Indians", "Rediscovery of America", "Black Sun", "Mighty Red",
    "Berry Pickers", "Navajo Kitchen", "Indigenous Ingenuity", "Prescribe You a Cat", "Looking for Is in the Library",
    "Convenience Store Woman", "Diary of a Young Girl", "Pippi Longstocking", "Silent Spring", "Beloved", "Cheat Sheet",
    "When in Rome", "Junie B", "My Brilliant Friend", "Persepolis", "Travelling Cat",
    "Toni Morrison", "Anne Frank", "Louise Erdrich", "Rachel Carson", "Rachel Kushner", "Sarah Adams", "Elena Ferrante",
  ];
  for (const phrase of retired) assert.ok(!allText.includes(phrase), `"${phrase}" is still in the built site`);
  assert.doesNotMatch(allText, /covers\/[a-z0-9-]+\.png/);
  assert.doesNotMatch(allText, /released through our channels|Channel pricing from|Buy through our channel/);
});

test("every cover the pages ask for exists", () => {
  const asked = new Set(allText.match(/\/covers\/(?:3d\/)?[a-z0-9-]+\.webp/g) || []);
  assert.ok(asked.size >= 30, "expected the pages to reference the cover set");
  for (const file of asked) assert.ok(existsSync(join(root, file)), `${file} is referenced but missing`);
});

test("each sample title has a front, a back and three rendered views", () => {
  const source = readFileSync(new URL("../lib/catalog.ts", import.meta.url), "utf8");
  const slugs = [...source.matchAll(/slug: "([a-z0-9-]+)"/g)].map((match) => match[1]);
  assert.ok(slugs.length >= 20);
  for (const slug of slugs) {
    for (const file of [`covers/${slug}.webp`, `covers/${slug}-back.webp`, `covers/3d/${slug}-front.webp`, `covers/3d/${slug}-back.webp`, `covers/3d/${slug}-fore.webp`]) {
      assert.ok(existsSync(join(root, file)), `${file} is missing`);
    }
  }
});

test("the sitemap lists every public page and robots points to it", () => {
  const sitemap = read("sitemap.xml");
  const source = readFileSync(new URL("../lib/seo.ts", import.meta.url), "utf8");
  const routes = [...source.matchAll(/^ {2}"(\/[a-z]*)": \{/gm)].map((match) => match[1]);
  assert.ok(routes.length >= 14);
  for (const route of routes) assert.ok(sitemap.includes(`<loc>https://www.booksworldwide.net${route}</loc>`), `${route} is not in the sitemap`);
  assert.match(read("robots.txt"), /Sitemap: https:\/\/www\.booksworldwide\.net\/sitemap\.xml/);
});

test("the forms post to the service on the same domain", () => {
  assert.match(allText, /\/api\/contact/);
  assert.match(allText, /\/api\/distribution/);
});
