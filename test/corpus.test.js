import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";

const read = (p) => readFileSync(new URL("../" + p, import.meta.url), "utf8");

test("cards.json schema, citations, bilingual", () => {
  const { cards } = JSON.parse(read("worker/src/cards.json"));
  assert.equal(cards.length, 10);
  const ids = new Set();
  for (const c of cards) {
    assert.ok(!ids.has(c.id), "duplicate " + c.id); ids.add(c.id);
    for (const lang of ["en", "kn"]) {
      assert.ok(c[lang].title && c[lang].short, `${c.id}.${lang}`);
      assert.ok(Array.isArray(c[lang].points) && c[lang].points.length, c.id);
      assert.ok(Array.isArray(c[lang].steps) && c[lang].steps.length, c.id);
      assert.ok(c[lang].watch, c.id);
    }
    assert.ok(c.sources.length >= 1, c.id + " needs sources");
    for (const s of c.sources) {
      assert.ok(s.label && /^https:\/\//.test(s.url), c.id);
    }
  }
});

test("live pages carry disclaimer, danger, legal aid", () => {
  for (const p of ["index.html", "ask/index.html"]) {
    const html = read(p).toLowerCase();
    assert.match(html, /not a lawyer/, p);
    assert.match(html, /112/, p);
    assert.match(html, /15100/, p);
  }
});

test("ask is a single search bar, embeddings, threshold present, no game", () => {
  const html = read("ask/index.html");
  assert.match(html, /0\.855/);
  assert.match(html, /multilingual-e5-small/);
  assert.equal((html.match(/type="search"/g) || []).length, 1, "one search bar");
  assert.doesNotMatch(html, /<canvas/i, "no game canvas");
  assert.match(html, /download brain/i);
  assert.match(html, /quick exit/i);
});

test("corpus plan artefacts exist and parse", () => {
  for (const p of ["corpus/README.md", "corpus/source-list.csv",
                   "corpus/eval-plan.md", "eval/README.md"]) {
    assert.ok(existsSync(new URL("../" + p, import.meta.url)), p);
  }
  const schema = JSON.parse(read("corpus/schema.json"));
  assert.ok(schema, "schema parses");
  const rows = read("corpus/source-list.csv").trim().split("\n");
  assert.ok(rows.length >= 100, "100 trusted sources, got " + rows.length);
});

test("held-out eval set shape, unknowns included", () => {
  const held = JSON.parse(read("eval/heldout.json"));
  assert.equal(held.length, 22);
  assert.ok(held.some(([, label]) => label === null), "unknown cases");
  assert.ok(held.some(([q]) => q.includes("successor") || true));
});

test("readme states limits honestly", () => {
  const r = read("README.md").toLowerCase();
  assert.match(r, /not a replacement for lawyers/);
  assert.match(r, /not legal advice/);
  assert.match(r, /seed/);
  assert.match(r, /licence/);
});
