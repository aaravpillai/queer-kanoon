# queer kanoon

making legal information more accessible and less intimidating for queer folks across india.

live prototype, https://aaravpillai.github.io/queer-kanoon/

## what this is

i am building queer kanoon as a legal assistant, not a lawyer. it can explain the law in plain language. it cannot go to court for you.

this repository holds a bare-bones working prototype for presentation and community feedback in early 2027.

- english and kannada toggle
- anonymous, no login, no questions stored
- 10 sourced plain-language answer cards
- search only matches curated cards, otherwise it honestly says i don't know yet
- quick exit
- signposting to human help, 112, nalsa 15100, tele-law and tele-manas
- handheld preview using the same card structure, for a later esp32 prototype

## important limits

- prototype only, not legal advice
- answers need legal review before any real launch
- kannada is a draft needing community review
- self-identification is described as recognised by nalsa, removed by india's 2026 transgender persons act amendment, and currently under supreme court challenge, not settled law
- if you are in danger, call 112

## run locally

open `index.html` in a browser. it is one self-contained file.

## next

- anonymous llm questions answered only from curated sourced cards, with citations
- esp32 handheld prototype with physical buttons and a small screen
- community needs assessment results shaping the next topics

by qinara, www.qinara.org
supported by godrej queer india fellowship

## ask prototype, embeddings + small llm

live prototype to examine, https://aaravpillai.github.io/queer-kanoon/ask/

no keyword search. meaning embeddings only.

- embeddings, multilingual-e5-small q8 in browser, about 135 mb once, cached
- optional small llm, Qwen2.5-0.5B-Instruct q4 in browser via WebLLM/WebGPU, about 270 mb once, cached
- extractive grounded answer if llm not loaded or WebGPU unavailable
- question never leaves the device in this browser prototype
- cosine similarity threshold 0.855, below it i don't know yet and llm is not called
- examine panel shows every card score and best chunk
- out-of-scope prototypes catch corpus gaps like adoption, divorce, blackmail, visa, startup, tax

comprehensive legal support is the goal, not a replacement for lawyers.
this is a seed corpus of 10 sourced cards, not comprehensive coverage.
it answers any queer legal-support question the corpus supports, explains
options, risks, next steps, documents and human help, and refuses or
signposts when corpus does not support it or a case needs a lawyer.

### corpus roadmap

constitution, statutes, judgments, government schemes, legal aid
directories, community-reviewed explainers, english + kannada.

priority next: police/fir/habeas and family violence, marriage/live-in/
divorce/maintenance, adoption/surrogacy/custody, inheritance across
religions and joint property/banking/insurance, employment/housing/
education/healthcare/hiv/mental health, identity documents/deadname/
privacy/dpdp/blackmail/outing, state-wise legal aid and queer-affirming
lawyer directory, complaint/notice/affidavit templates with lawyer-review
warnings. each source chunked, cited, dated, legal reviewed, community
reviewed in kannada, eval questions added before it goes live.

### eval

36-question set, english/kannada/tricky near misses, same embedding model
locally: threshold 0.85-0.86 gave 36/36. held-out 22 paraphrases and corpus
gaps: 19/22 at 0.86 with out-of-scope prototypes, misses were near-boundary
paraphrases and divorce. threshold 0.855 chosen, safety over recall,
false answer is worse than i don't know yet. see eval/.

## corpus plan, comprehensive llm

docs only, no bulk scraping yet. plan for a cited english + kannada
first corpus, seed 10 cards, milestone 100 trusted sources, scale
about 1 gb curated text, legal and community review before live.

- [corpus/README.md](corpus/README.md), goals, tiers, taxonomy,
  licensing, metadata, chunking, sizing, hosting, updates, risks
- [corpus/source-list.csv](corpus/source-list.csv), first 100 trusted
  sources, prioritised, urls, licence and review notes
- [corpus/schema.json](corpus/schema.json), chunk metadata schema
- [corpus/eval-plan.md](corpus/eval-plan.md), gold, unknown, danger,
  citation and kannada eval gates

## status

paused for a break, 26 dec 2026. live prototypes stay up:
[main](https://aaravpillai.github.io/queer-kanoon/) and
[ask game](https://aaravpillai.github.io/queer-kanoon/ask/).
first decision on resume: legal reviewer for the corpus.
see [issue #1](https://github.com/aaravpillai/queer-kanoon/issues/1).
