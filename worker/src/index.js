// queer kanoon ask worker. NOT deployed yet.
// POST /ask {question, lang} -> {answer, sources, matched_card_ids, disclaimer}
//
// privacy: questions are never stored or logged by this code.
// no database, no kv, no analytics. the only outbound call is
// cloudflare workers ai inference for the matched cards.
import { retrieveCards, isDanger } from "./retrieval.js";
import {
  MODEL, MAX_QUESTION_CHARS, MAX_TOKENS, TEMPERATURE,
  DISCLAIMER, UNKNOWN, DANGER_NOTE, buildMessages,
} from "./guardrails.js";

const ALLOWED_ORIGINS = new Set([
  "https://aaravpillai.github.io",
  "http://localhost:8000",
  "http://127.0.0.1:8000",
  "http://localhost:8787",
  "http://127.0.0.1:8787",
]);

// basic in-memory rate limit, per isolate. resets when the isolate
// restarts, so it is abuse friction, not a hard guarantee. the real
// cost cap is the free-plan daily neuron limit, which fails closed.
const RATE_LIMIT = 20; // requests
const RATE_WINDOW_MS = 60_000; // per minute, per ip
const hits = new Map();

function rateLimited(ip) {
  const now = Date.now();
  const list = (hits.get(ip) || []).filter((t) => now - t < RATE_WINDOW_MS);
  list.push(now);
  hits.set(ip, list);
  if (hits.size > 5000) hits.clear(); // crude memory guard
  return list.length > RATE_LIMIT;
}

function corsHeaders(origin) {
  return ALLOWED_ORIGINS.has(origin)
    ? {
        "Access-Control-Allow-Origin": origin,
        "Access-Control-Allow-Methods": "POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
        Vary: "Origin",
      }
    : { Vary: "Origin" };
}

function json(body, status, origin) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...corsHeaders(origin) },
  });
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const url = new URL(request.url);

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: corsHeaders(origin) });
    }
    if (url.pathname !== "/ask" || request.method !== "POST") {
      return json({ error: "not found" }, 404, origin);
    }
    if (!ALLOWED_ORIGINS.has(origin)) {
      return json({ error: "origin not allowed" }, 403, origin);
    }
    const ip = request.headers.get("CF-Connecting-IP") || "unknown";
    if (rateLimited(ip)) {
      return json({ error: "too many questions, wait a minute" }, 429, origin);
    }

    let body;
    try {
      body = await request.json();
    } catch {
      return json({ error: "send json {question, lang}" }, 400, origin);
    }
    const question = typeof body.question === "string" ? body.question.trim() : "";
    const lang = body.lang === "kn" ? "kn" : "en";
    if (!question) return json({ error: "question is empty" }, 400, origin);
    if (question.length > MAX_QUESTION_CHARS) {
      return json({ error: `question too long, max ${MAX_QUESTION_CHARS} characters` }, 400, origin);
    }

    const danger = isDanger(question);
    const {unknown, matched: cards, ranked} = await retrieveCards(env, question);

    // no relevant card -> honest unknown, llm is never called.
    if (unknown) {
      return json(
        {
          answer: (danger ? DANGER_NOTE[lang] + " " : "") + UNKNOWN[lang],
          sources: [],
          matched_card_ids: [],
          disclaimer: DISCLAIMER[lang],
        },
        200,
        origin
      );
    }

    let answer;
    try {
      const result = await env.AI.run(MODEL, {
        messages: buildMessages(question, cards, lang),
        max_tokens: MAX_TOKENS,
        temperature: TEMPERATURE,
      });
      answer = (result.response || "").trim();
    } catch {
      // free daily limit exhausted or model error: fail honest,
      // fall back to the card short answers, never a raw error.
      answer = cards.map((c) => (lang === "kn" ? c.kn.short : c.en.short)).join(" ");
    }
    if (!answer) {
      answer = cards.map((c) => (lang === "kn" ? c.kn.short : c.en.short)).join(" ");
    }
    if (danger) answer = DANGER_NOTE[lang] + " " + answer;

    const sources = [];
    const seen = new Set();
    for (const c of cards) {
      for (const s of c.sources) {
        if (!seen.has(s.url)) {
          seen.add(s.url);
          sources.push({ label: s.label, url: s.url });
        }
      }
    }

    return json(
      {
        answer,
        sources,
        matched_card_ids: cards.map((c) => c.id),
        scores: ranked.map(r=>({card:r.card,score:r.score})),
        disclaimer: DISCLAIMER[lang],
      },
      200,
      origin
    );
  },
};
