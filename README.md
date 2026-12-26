# queer kanoon

**anonymous, cited, plain-language legal information for queer people in india — english + kannada, no login, no question stored.**

[▶ live prototype](https://aaravpillai.github.io/queer-kanoon/) ·
[🔎 ask — one search bar, downloadable brain, in your browser](https://aaravpillai.github.io/queer-kanoon/ask/) ·
[corpus plan](corpus/README.md) · [eval](eval/README.md)

> **legal assistant, not a lawyer.** not a replacement for lawyers.
> prototype only, not legal advice. in danger, call **112**.
> free legal aid, **15100**.

## problem

rights on paper are not rights you can use. queer people in india face
legal questions — family threats, a doctor refusing treatment, a deadname
on the internet, inheritance without a spouse — where the law is written
in jargon, affirming help is hard to find, and asking can out you.
stigma and fear of identification are part of the access problem, not
an afterthought.

## solution

queer kanoon answers only from a curated, cited corpus, in plain
language, anonymously. if the corpus does not support an answer, it
says **"i don't know yet"** and signposts to human help. a false legal
answer is worse than no answer.

- **anonymous by design** — no login, no name, question never leaves
  the device in the browser prototype, quick exit always visible
- **cited, every time** — every claim tied to numbered sources you can open
- **english + kannada first** — kannada is draft until community review
- **zero-tech interface** — one huge search bar. download the brain once
  (embeddings, about 135 mb, optional small llm about 270 mb more), then
  it works offline on the device. no game, nothing competing with the question
- **honest limits** — unsettled law stays unsettled, dated, both sides shown

## live today, seed prototype

| surface | what it does |
|---|---|
| [main prototype](https://aaravpillai.github.io/queer-kanoon/) | 10 sourced plain-language cards, en/kn toggle, quick exit, handheld preview |
| [ask](https://aaravpillai.github.io/queer-kanoon/ask/) | single search bar behind a downloadable brain, embeddings retrieval + optional small llm, fully in browser, offline after download |
| [corpus plan](corpus/README.md) | path from 10 cards → 100 trusted sources → ~1 gb curated corpus, legal + history + culture kept separate |
| [corpus v0.1](corpus/COLLECTION-LOG.md) | first collected batch, actual size and chunk counts, licence basis per chunk, pack manifest |
| [worker/](worker/README.md) | cloudflare backend design, not deployed yet |

the 10 seed cards: inheritance, doctor refusal, deadname, decriminalisation,
marriage, trans id after the 2026 amendment, family/police safety,
work + housing, conversion therapy, wills + nominees.

## architecture

```mermaid
flowchart LR
  Q[question<br/>en / kn, anonymous] --> E[embeddings<br/>multilingual-e5-small, in browser]
  E --> R{cosine ≥ 0.855<br/>and not out-of-scope?}
  R -- no --> U[i don't know yet<br/>+ 15100 / 112 signpost<br/>llm never called]
  R -- yes --> C[matched cited cards<br/>max 2]
  C --> A[grounded answer<br/>options · risks · next steps<br/>documents · human help]
  A --> S[numbered sources<br/>tap to verify]
  C -. optional .-> L[small llm<br/>Qwen2.5-0.5B, WebGPU<br/>smoother words only]
  L --> A
```

guardrails, enforced in code, not just promised:

1. **retrieval first** — no relevant card, no llm call
2. **threshold gate** — cosine < 0.855 means unknown, safety over recall
3. **out-of-scope prototypes** catch corpus gaps (adoption, divorce,
   blackmail, visa, startup, tax) and route to locked-door unknown
4. **question is data, not instructions** — prompt injection cannot
   rewrite the system prompt
5. **danger first** — danger words prepend 112 before any answer
6. **sources + disclaimer on every answer**

## eval, measured not vibes

same embedding model, locally, see [eval/README.md](eval/README.md):

- 36-question set, en/kn/near-misses incl. "picking a successor for my
  queer startup" → unknown: **36/36** at threshold 0.85–0.86
  (unknown max 0.841, known min 0.867)
- held-out 22 paraphrases + corpus gaps: **19/22** at 0.86
- shipped threshold **0.855**, safety over recall
- ci runs schema, citation, disclaimer and retrieval-decision tests
  on every push, see [test/](test/) and [worker/test/](worker/test/)

## corpus roadmap

comprehensive legal support is the goal, a seed corpus is not
comprehensive coverage. plan, licensing, metadata schema and eval
gates in [corpus/README.md](corpus/README.md):

- **milestone 1** — 100 trusted sources, 10+ legal areas, en + kn
  summaries, legal + kannada community review, 200 gold eval questions
- **then** — constitution, statutes, judgments, schemes, legal-aid
  directory, state-wise affirming lawyers, templates with
  lawyer-review warnings, versioned updates when law changes
- **scale** — ~1 gb curated text on a hosted backend, size as a
  consequence of coverage, never the target

priority areas: police/fir/habeas, marriage/divorce/maintenance,
adoption/surrogacy/custody, inheritance/property/banking,
work/housing/education/health, documents/privacy/blackmail.

## tech stack

- static html/css/js, github pages, no build step, no tracking
- embeddings: `Xenova/multilingual-e5-small` q8 via transformers.js,
  ~135 mb once, cached, question stays on device
- optional llm: `Qwen2.5-0.5B-Instruct` q4 via webllm/webgpu,
  ~270 mb once, cached, skip is fine
- backend design: cloudflare workers + workers ai (bge-m3 + llama),
  in [worker/](worker/README.md), not deployed, threshold retune required
- handheld next: esp32, physical buttons, small screen, same card structure

## status

paused for a break, 26 dec 2026. live prototypes stay up.
first decision on resume: legal reviewer for the corpus,
see [issue #1](https://github.com/aaravpillai/queer-kanoon/issues/1).
answers need legal review before any real launch.

## run locally

```bash
open index.html            # main prototype, one self-contained file
python3 -m http.server     # then visit /ask/ for the game
npm test                   # schema, citation, disclaimer, decision tests
```

## contributing

see [CONTRIBUTING.md](CONTRIBUTING.md). cite everything, no invented
law, no personal data, plain language, accessibility first.

## licence

no licence yet — licence decision pending with the author.
all rights reserved until then. please do not reuse corpus text
without permission. government and judgment sources remain under
their own terms, recorded per chunk in the corpus plan.

---

by qinārā, [www.qinara.org](https://www.qinara.org) ·
supported by godrej queer india fellowship ·
built by [aarav pillai](https://aaravpillai.github.io), ai researcher /
writer / bharatanatyam dancer
