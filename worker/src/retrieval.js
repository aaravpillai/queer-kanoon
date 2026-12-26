// embedding retrieval, no keyword search.
// corpus chunks + example questions + out-of-scope prototypes are
// embedded with bge-m3 on cloudflare workers ai. cosine similarity,
// threshold gate, below threshold llm is never called.
// NOTE: threshold tuned for browser multilingual-e5-small (0.855).
// bge-m3 scores differ, re-run eval and retune before deploying worker.
import data from "./cards.json" with { type: "json" };
import examples from "./examples.json" with { type: "json" };
import outOfScope from "./outofscope.json" with { type: "json" };

export const CARDS = data.cards;
export const EMBED_MODEL = "@cf/baai/bge-m3";
export const THRESHOLD = 0.855;

export function buildChunks() {
  const chunks = [];
  for (const c of CARDS) {
    chunks.push({ card: c.id, text: `${c.en.title} ${c.en.short}` });
    for (const p of c.en.points || []) chunks.push({ card: c.id, text: `${c.en.title} ${p}` });
    chunks.push({ card: c.id, text: `${c.kn.title} ${c.kn.short}` });
    for (const q of examples[c.id] || []) chunks.push({ card: c.id, text: q });
  }
  for (const q of outOfScope) chunks.push({ card: "__unknown__", text: q });
  return chunks;
}

export const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);

export function rankChunks(queryVector, chunks, vectors) {
  const best = {};
  chunks.forEach((c, i) => {
    const score = dot(queryVector, vectors[i]);
    if (!best[c.card] || score > best[c.card].score)
      best[c.card] = { card: c.card, score, chunk: c.text };
  });
  return Object.values(best).sort((a, b) => b.score - a.score);
}

export function decide(ranked, threshold = THRESHOLD) {
  const top = ranked[0];
  if (!top || top.card === "__unknown__" || top.score < threshold)
    return { unknown: true, matched: [], ranked };
  const matched = ranked
    .filter((r) => r.card !== "__unknown__" && r.score >= threshold)
    .slice(0, 2)
    .map((r) => CARDS.find((c) => c.id === r.card));
  return { unknown: false, matched, ranked };
}

let cache = null;
export async function retrieveCards(env, question) {
  if (!cache) {
    const chunks = buildChunks();
    const out = await env.AI.run(EMBED_MODEL, { text: chunks.map((c) => c.text) });
    cache = { chunks, vectors: out.data };
  }
  const q = await env.AI.run(EMBED_MODEL, { text: [question] });
  return decide(rankChunks(q.data[0], cache.chunks, cache.vectors));
}

const DANGER = ["danger","kill me","beating","attack","suicide","locked in","threatening","ಅಪಾಯ","ಕೊಲ್ಲು","ಹೊಡೆಯು","ಬೆದರಿಕೆ"];
export function isDanger(query) {
  const q = String(query).toLowerCase();
  return DANGER.some((w) => q.includes(w));
}
