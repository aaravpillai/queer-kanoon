import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";

const read = (p) => readFileSync(new URL("../" + p, import.meta.url), "utf8");
const COLLECTIONS = ["legal", "history", "culture"];

function loadCollection(name) {
  const lines = read(`corpus/collections/${name}/chunks.jsonl`).trim().split("\n");
  const chunks = lines.map((l) => JSON.parse(l)); // throws if any line is not json
  const sources = JSON.parse(read(`corpus/collections/${name}/sources.json`)).sources;
  return { chunks, sources };
}

test("v0.1 collections exist with readme, chunks and sources", () => {
  for (const name of COLLECTIONS) {
    for (const f of ["README.md", "chunks.jsonl", "sources.json"]) {
      assert.ok(existsSync(new URL(`../corpus/collections/${name}/${f}`, import.meta.url)), `${name}/${f}`);
    }
  }
  for (const p of ["corpus/pack-manifest.json", "corpus/COLLECTION-LOG.md", "corpus/schema-v0.1-notes.md"]) {
    assert.ok(existsSync(new URL("../" + p, import.meta.url)), p);
  }
});

test("first batch is 25-50 sources with chunks, honestly sized", () => {
  let sources = 0, chunks = 0;
  for (const name of COLLECTIONS) {
    const c = loadCollection(name);
    sources += c.sources.length; chunks += c.chunks.length;
    assert.ok(c.chunks.length >= 5, name + " has a real first batch");
  }
  assert.ok(sources >= 25 && sources <= 50, "25-50 sources, got " + sources);
  assert.ok(chunks >= sources, "at least one chunk per source on average");
  const manifest = JSON.parse(read("corpus/pack-manifest.json"));
  assert.equal(manifest.actual_v0_1.total_sources, sources);
  assert.equal(manifest.actual_v0_1.total_chunks, chunks);
  assert.ok(manifest.actual_v0_1.total_collection_bytes < 1_000_000,
    "v0.1 actuals stay honest, nowhere near 1 gb");
});

test("every chunk has required fields, licence, draft status, https url", () => {
  const schema = JSON.parse(read("corpus/schema.json"));
  const required = schema.required;
  const collections = schema.properties.collection.enum;
  const areas = schema.properties.legal_area.enum;
  const types = schema.properties.source_type.enum;
  const ids = new Set();
  for (const name of COLLECTIONS) {
    const { chunks, sources } = loadCollection(name);
    const sourceIds = new Set(sources.map((s) => s.id));
    for (const s of sources) {
      assert.equal(s.collection, name, s.id);
      assert.ok(/^https:\/\//.test(s.url), s.id + " https url");
      assert.ok(s.licence_basis && s.licence_basis.length > 20, s.id + " licence basis");
      assert.equal(s.review_status, "draft", s.id + " draft, no reviewer yet");
      assert.ok(s.chunk_ids.length >= 1, s.id + " backs at least one chunk");
    }
    for (const c of chunks) {
      assert.ok(!ids.has(c.id), "duplicate chunk id " + c.id); ids.add(c.id);
      for (const f of required) assert.ok(c[f] !== undefined && c[f] !== null && c[f] !== "", `${c.id} missing ${f}`);
      assert.equal(c.collection, name, c.id + " filed in its own collection");
      assert.ok(collections.includes(c.collection), c.id);
      assert.ok(areas.includes(c.legal_area), c.id + " legal_area in schema enum");
      assert.ok(types.includes(c.source_type), c.id + " source_type in schema enum");
      assert.ok(sourceIds.has(c.source_id), c.id + " source_id resolves in sources.json");
      assert.ok(c.title && c.title_en && c.text && c.plain_summary_en, c.id + " title/text/summary");
      assert.ok(c.licence_basis && c.licence_basis.length > 20, c.id + " licence_basis present");
      assert.equal(c.review_status, "draft", c.id + " draft until legal/community review");
      assert.equal(c.legal_reviewer, null, c.id + " no invented legal reviewer");
      assert.ok(/^https:\/\//.test(c.url), c.id + " https url");
      assert.ok(c.url_status, c.id + " url verification status recorded");
      assert.equal(c.retrieved_on, "2026-12-26", c.id);
      assert.equal(c.corpus_version, "0.1.0", c.id);
      assert.ok(Number.isInteger(c.authority_level) && c.authority_level >= 1 && c.authority_level <= 5, c.id);
      assert.equal(typeof c.unsettled_law, "boolean", c.id + " unsettled flag");
      assert.equal(typeof c.danger_relevant, "boolean", c.id + " danger flag");
      if (c.permission_needed) {
        assert.equal(c.text_basis, "metadata-only", c.id + " permission-needed means no copied text");
      }
    }
  }
});

test("collection separation: history and culture never masquerade as law", () => {
  for (const name of ["history", "culture"]) {
    const { chunks } = loadCollection(name);
    for (const c of chunks) {
      assert.equal(c.legal_area, name, c.id + " legal_area matches its non-legal collection");
      assert.ok(c.authority_level >= 3, c.id + " not constitution/statute authority");
      assert.match(c.text.toLowerCase(), /not (current )?law/, c.id + " says it is not law");
    }
  }
  const legal = loadCollection("legal").chunks;
  for (const c of legal) {
    assert.ok(!["history", "culture"].includes(c.legal_area), c.id + " legal chunk, legal area");
  }
  // the unsettled trans-id position is flagged, with both positions named
  const transId = legal.find((c) => c.id === "legal-trans-act-certificate-001");
  assert.ok(transId && transId.unsettled_law, "trans id chunk flagged unsettled");
  assert.match(transId.text, /2026/);
  assert.match(transId.text.toLowerCase(), /challeng/);
});

test("pack manifest carries model, shard, offline and 1gb maths plan", () => {
  const m = JSON.parse(read("corpus/pack-manifest.json"));
  assert.match(m.models.embeddings.model, /multilingual-e5-small/);
  assert.ok(m.models.embeddings.estimated_bytes > 0);
  assert.ok(m.models.optional_llm.estimated_bytes > 0);
  assert.match(JSON.stringify(m.quantisation_plan), /int8/);
  assert.match(JSON.stringify(m.shard_plan), /lazy|on demand/i);
  assert.match(JSON.stringify(m.offline_pwa_plan), /service_worker|service worker/i);
  assert.match(JSON.stringify(m.offline_pwa_plan), /OPFS|Cache Storage/);
  assert.ok(m.path_to_1gb.assumptions.total_bytes_per_chunk_in_pack > 0);
  assert.match(m.path_to_1gb.maths, /1 GiB/);
  assert.match(m.status.toLowerCase(), /not a 1 gb/);
});
