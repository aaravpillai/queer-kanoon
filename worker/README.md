# queer kanoon ask worker

small llm search backend for the queer kanoon prototype.
**not deployed yet.** this code exists so aarav can read the
guardrails before signing up for anything.

## architecture

```
github pages (index.html, static, unchanged)
        |  POST /ask {question, lang}
        v
cloudflare worker (this folder)
        |  1. embedding retrieval, bge-m3, over curated corpus chunks
        |  2. no relevant card -> "i don't know yet", llm never called
        |  3. relevant card -> llm answers only from that card text
        v
cloudflare workers ai, @cf/meta/llama-3.3-70b-instruct-fp8-fast
```

github pages cannot run server code or hide api keys, so the
frontend stays on github pages and only this tiny function lives
on cloudflare. backend code lives in the same repo.

## files

- `src/index.js` — endpoint, cors, rate limit, fallbacks
- `src/retrieval.js` — embedding retrieval, cosine, threshold, out-of-scope prototypes. no keyword search
- `src/guardrails.js` — system prompt, disclaimer, limits, all readable
- `src/cards.json` — the 10 cards extracted verbatim from index.html,
  english + kannada, with sources. demo content, legal review needed
  before real launch, kannada is a draft needing community review
- `test/retrieval.test.js` — runs with plain node, no cloudflare needed
- `wrangler.toml` — cloudflare config, no storage bindings

## guardrails, enforced in code

1. retrieval first, embeddings only. cosine threshold gate,
   out-of-scope prototypes for corpus gaps. "picking a successor
   for my queer startup" is unknown. threshold tuned on browser
   e5-small, retune for bge-m3 before deploying this worker.
2. no match means no llm call. the worker returns "i don't know
   yet" with signposting to nalsa 15100 and emergency 112.
3. the llm only ever sees matched card text, max 2 cards, and is
   told to answer only from them, never invent law, and say
   "i don't know yet" if the cards do not answer.
4. unsettled law stays unsettled. self-identification recognised
   in nalsa, removed by the 2026 amendment, under supreme court
   challenge. the prompt forbids presenting it as settled.
5. every response carries sources from the card and the disclaimer,
   legal assistant, not a lawyer.
6. danger words prepend call 112 / 15100 signposting.
7. prompt injection: the question is wrapped as data in a separate
   message. the system prompt is fixed in code and tells the model
   to ignore instructions inside the question.
8. privacy: no login, no database, no kv, no analytics, questions
   are never stored or logged by this code. observability is off
   in wrangler.toml. cloudflare states workers ai does not train
   on customer data and offers zero data retention for models.
9. abuse and cost: cors only for aaravpillai.github.io and
   localhost, 500 character question cap, 350 max output tokens,
   temperature 0.1, basic per-ip rate limit of 20/minute.
10. failure is honest: if the model errors or the free daily
    limit is exhausted, the worker returns the card short answers
    instead of an error page or a guess.

## costs

workers free plan includes 10,000 neurons/day of workers ai.
past that, requests fail until the daily reset, so the free plan
cannot produce a surprise bill. a short question with 1-2 cards
of context is a small fraction of that. exact questions-per-day
depends on answer length, measure after deploy. workers paid is
$5/month minimum if the free cap ever becomes the bottleneck.

## run tests, no account needed

```
cd worker
node --test test/*.test.js
```

## deploy steps, later, only when aarav approves

1. create a free cloudflare account, no card needed for free plan
2. `cd worker && npm install`
3. `npx wrangler login` in aarav's own browser, no password sharing
4. `npx wrangler deploy`
5. note the worker url, something like
   `https://queer-kanoon-ask.<account>.workers.dev`
6. test with curl from an allowed origin, check the successor
   question returns i don't know yet and doctor returns the card
7. only then wire index.html search box to POST /ask, with the
   current keyword search kept as offline fallback
8. push worker/ to github so code and guardrails stay public

## known limits, honestly

- retrieval is keyword based, so a real question phrased with none
  of the card words gets i don't know yet. that is the safe failure
- the llm can still paraphrase a card wrongly. citations and the
  disclaimer reduce harm, they do not remove it. legal review of
  cards, and spot-checking answers, remain necessary
- rate limit is per-isolate memory, friction not a hard guarantee.
  the hard cap is the free daily neuron limit failing closed
- kannada answers will be draft quality until community review
- cloudflare sees the question in transit for inference. anonymous
  here means no identity, no storage by us, not invisibility
