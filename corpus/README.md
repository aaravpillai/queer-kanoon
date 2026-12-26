# queer kanoon corpus plan

making legal information more accessible and less intimidating for queer
folks across india.

this is a plan, not a scrape. no bulk data has been collected yet.
the live game at https://aaravpillai.github.io/queer-kanoon/ask/ is
unchanged by this document.

## the goal in one line

a comprehensive, cited, english + kannada first corpus that lets a small
llm answer any queer legal-support question the corpus actually supports,
explain options, risks, next steps, documents and human help, and say
i don't know yet when it does not. legal assistant, not a lawyer, not a
replacement for lawyers.

comprehensive means curated and current, not just huge. 1 gb of raw legal
text is easy to scrape. 1 gb of trusted, dated, jurisdiction-tagged,
legal-reviewed, community-reviewed queer legal data is the real work.
scraping first and reviewing later would hallucinate law at vulnerable
people. so we go slow. perfect golden egg over fast.

## goals

- answer queer legal-support questions in plain english and kannada,
  for people with zero technical background, through the game ui.
- every claim cited to a source chunk a user can open and check.
- name gaps honestly. no marriage law, no comprehensive anti-discrimination
  law for sexual orientation, unsettled trans id law. gaps are content.
- signpost human help in every answer, 112 in danger, free legal aid
  15100, tele-law, district legal services, affirming lawyers and
  community organisations where verified.
- anonymous by design. no login, no names, no stored questions.
- corpus that can grow from 10 cards to 100 trusted sources to about
  1 gb without changing the answer contract.

## non-goals

- not a lawyer, not legal advice for a specific case, no court filing,
  no representing anyone, no predicting case outcomes.
- no drafting that pretends to be lawyer-approved. templates only with
  lawyer-review warnings.
- no scraping private, paywalled, or personal data. no user questions
  in the corpus. no outing anyone, ever.
- no english-only launch that treats kannada as an afterthought, and
  no machine translation published without community review.
- no size target for its own sake. a smaller reviewed corpus beats a
  1 gb unreviewed one, every time.

## corpus tiers

### tier 0, seed, live now

10 sourced cards, english + kannada draft, in worker/src/cards.json and
the /ask/ game. inheritance, doctor refusal, deadname, decriminalisation,
marriage, trans id after the 2026 amendment, family/police safety,
work + housing, conversion therapy, wills + nominees. embeddings
retrieval, threshold, unknown path, citations. this proves the pipe,
not the coverage.

### tier 1, first milestone, 100 trusted sources

the first real corpus. 100 sources from corpus/source-list.csv,
prioritised, each collected manually or by a reviewed script, chunked,
metadata-tagged, legal-reviewed, kannada plain-language summary written
and community-reviewed, eval questions added before it goes live.

exit criteria for tier 1

- 100 sources ingested with full metadata, no orphan chunks.
- 10 legal areas covered, see taxonomy below, no area empty.
- 200 gold eval questions, english + kannada, unknown and danger sets.
- citation accuracy checked by a human on a sample, target 100 percent
  of sampled claims traceable to a chunk.
- legal reviewer sign-off recorded per source, reviewer named in
  metadata, date recorded.
- kannada summaries reviewed by a kannada-speaking community reviewer,
  not only translated.

### tier 2, state depth, about 100 mb text

karnataka first, because the needs assessment is karnataka-first, then
states by community demand. state policies, high court judgments,
district legal services directories, state schemes, rent and labour
rules that differ by state, affirming lawyer and organisation directory
with consent and re-verification dates.

### tier 3, scale, about 1 gb text

full statutes and rules with amendment history, supreme court and high
court judgment sets per topic, gazette notifications, ministry scheme
guidelines and forms, law commission reports, parliamentary debates
where relevant, plain-language explainers in more languages in an order
aarav chooses, templates library. at this size the corpus lives on a
hosted backend, not in the browser. the game ui stays the same, only
the pipe behind it grows.

size is a consequence of coverage, never the target. if tier 1 answers
most real questions well, tier 3 waits.

## legal areas taxonomy

every chunk gets one primary area and optional secondary areas.
areas map to doors in the game, so users see the same map.

1. core rights, constitution, equality, privacy, decriminalisation
2. identity + documents, trans id, name and gender change, deadname,
   aadhaar, passport, voter id, certificates, school and work records
3. family + safety, family threats, forced marriage, confinement,
   habeas corpus, police protection, domestic violence, chosen family
4. police + courts, fir, arrest rights, bail basics, legal aid,
   lok adalat, court process, protection orders
5. relationships, marriage, live-in, divorce, maintenance, domestic
   partnership paperwork, joint property, hospital next-of-kin
6. children, adoption, surrogacy, custody, guardianship, ivf access,
   school admission and records
7. property + money, inheritance across religions, wills, nominees,
   banking, insurance, joint accounts, tenancy and housing
8. work + education, firing, workplace discrimination, posh, campus
   harassment, scholarships, reservations where applicable
9. health, doctor refusal, conversion therapy, hiv, mental health,
   gender-affirming care access, medical records, insurance denial
10. digital + privacy, blackmail, outing, private photos, dpdp,
    platform complaints, cybercrime reporting, right to be forgotten
11. schemes + welfare, central and state schemes, pensions, housing,
    ration, health insurance, transgender welfare boards
12. human help directory, legal aid, tele-law, affirming lawyers,
    community organisations, crisis lines, with verification dates

## source types, in trust order

authority level is stored per chunk. higher authority wins conflicts,
and conflicts are shown, not hidden.

1. constitution and bare acts, india code, legislative department.
   https://www.indiacode.nic.in/
2. gazette notifications, rules, amendments, e-gazette.
   https://egazette.gov.in/
3. supreme court judgments and orders, official site and e-scr.
   https://www.sci.gov.in/
4. high court judgments, official high court sites, karnataka first.
   https://karnatakajudiciary.kar.nic.in/
5. ministries and regulators, social justice and empowerment,
   women and child development, health, labour, education, meity,
   national medical commission, ugc, rbi and irdai for nominee rules.
6. legal services, nalsa, state and district legal services
   authorities, tele-law. https://nalsa.gov.in/ ,
   https://karnataka.nalsa.gov.in/ , https://www.tele-law.in/
7. statutory bodies and portals, national portal for transgender
   persons https://transgender.dosje.gov.in/ , cara for adoption
   https://cara.wcd.gov.in/ , uidai, passport seva, cybercrime portal
   https://cybercrime.gov.in/
8. law commission, parliamentary committee reports, pib releases
   for scheme announcements, always traced back to the gazette or
   ministry guideline before a claim goes live.
9. indian kanoon for discovery and cross-checking judgments and laws.
   https://indiankanoon.org/ . discovery, not sole authority, and its
   api terms and attribution must be honoured if used programmatically.
10. community and civil-society explainers, only with permission,
    named authors, dates, and legal review. never anonymous blog text
    presented as law.
11. news, only to flag that something changed and trigger a check
    against a primary source. news never grounds a legal claim alone.

the first 100 are listed, prioritised, in corpus/source-list.csv.
urls there are portal or document urls. rows marked unverified must be
opened and confirmed by a human before collection. do not invent deep
links to judgments or notifications.

## licensing and copyright rules

- government of india material, acts, rules, judgments, gazette,
  ministry guidelines. indian copyright law, section 52(1)(q) of the
  copyright act, 1957, permits reproduction of acts, rules, court
  judgments and official reports in defined circumstances. that is a
  starting point, not a blanket licence for everything on a .gov.in
  site. record the basis per source, keep attribution, keep the
  official url, do not imply government endorsement.
- judgments, quote and chunk with citation, court, date, case number.
  respect anonymisation and masking orders, especially in sexual
  offence, family, and right-to-be-forgotten matters. if a court
  masked a name, our corpus keeps it masked.
- community explainers, books, articles, ngo toolkits. written
  permission or an open licence, recorded in metadata, or we write
  our own explainer from primary sources and cite them.
- databases, indian kanoon and commercial databases have their own
  terms. no bulk scraping against terms. use official sources for
  the corpus, databases for discovery, api only under its terms with
  attribution.
- images, logos, forms. forms from government portals can be linked,
  not republished as ours. no godrej, qinara, or court logos implying
  endorsement.
- every chunk stores licence basis and attribution text. if basis is
  unclear, chunk stays in quarantine, not in the live index.

## collection ethics

- public, citable, consented sources only. no private groups, no
  leaked documents, no personal case details.
- directory entries, lawyers and organisations listed only with
  consent, with a re-verification date, and a removal route.
- needs-assessment material enters the corpus only as anonymised,
  aggregated themes, never raw responses, never anything that could
  identify a respondent.
- respect robots.txt and site terms, rate-limit collection, identify
  the crawler honestly if one is ever built, cache locally, collect
  once, review, then index.
- deadname and outing risk review for every judgment and story.
  a legally public document can still harm a person if we amplify it.
  when in doubt, summarise the principle, omit the person.
- caste, religion, disability, hiv status, sex work, migration.
  corpus language must not reproduce stigma from source text in
  plain-language summaries. reviewers flag this explicitly.

## metadata schema

one record per chunk. full example in corpus/schema.json.

required fields

- id, stable, human-readable, never reused
- title, plain title, english, kannada title when reviewed
- text, the chunk, and plain_summary_en, plain_summary_kn
- source, publisher, source_type, authority_level 1 to 5
- url, official url, retrieved_on, source_date, effective_from,
  effective_to where known
- jurisdiction, india, karnataka, other state, district where relevant
- language, en, kn, hi, other, and translation_status
- legal_area primary and secondary, topics, game_door
- licence_basis, attribution
- review, legal_reviewer, legal_reviewed_on, community_reviewer,
  community_reviewed_on, review_status, draft, legal-reviewed,
  community-reviewed, live, quarantined, retired
- version, corpus_version, supersedes, superseded_by, change_note
- safety, danger_relevant, unsettled_law flag, escalation note

no metadata, no index. a chunk without source, date, jurisdiction and
review status cannot go live, however good it sounds.

## chunking

- chunk by meaning, not by fixed characters alone. one section, one
  rule, one holding, one scheme eligibility rule, one procedure step
  set per chunk where possible.
- target 300 to 700 tokens per chunk, hard cap about 900, overlap
  only where a definition would otherwise be orphaned.
- keep the citation inside the chunk, act and section, case name and
  date, scheme and guideline clause, so retrieval cannot separate a
  claim from its source.
- plain-language summary is a separate field, written by us, reviewed,
  never presented as the legal text itself. the llm cites the chunk,
  the user can open the source.
- kannada summary is written or reviewed by a kannada speaker, stored
  beside english, same chunk id, translation_status tracked.
- tables, eligibility, fees, timelines, keep as structured text in
  the chunk, do not flatten away conditions.

## embeddings and index sizing, estimates

assumptions, stated so they can be challenged. average chunk 500
tokens, about 2 kb text. embedding 1024 dimensions, bge-m3 class,
float32 4 kb per chunk, int8 quantised about 1 kb. metadata and text
stored beside vectors. hnsw index overhead roughly 1.5x raw vectors.

- 10 mb text, about 5,000 chunks. vectors about 20 mb float32,
  5 mb int8. fits in browser with effort, fine on a small worker.
- 100 mb text, about 50,000 chunks. vectors about 200 mb float32,
  50 mb int8. hosted index recommended, cloudflare vectorize or
  postgres pgvector class. browser download no longer kind.
- 1 gb text, about 500,000 chunks. vectors about 2 gb float32,
  500 mb int8, index with overhead roughly 0.75 to 3 gb depending
  on quantisation. hosted vector database required, plus object
  storage for source documents, plus a real update pipeline.

embedding cost is one-time per chunk plus re-embedding on model change.
query cost is one embedding plus one small llm answer. at prototype
scale, free tiers cover it. at public scale, rate limits, caching of
chunk embeddings, short answers, and a hard daily cap protect the bill.
model change means re-embed everything and re-tune the unknown
threshold. budget for that, do not mix vectors from two models.

## storage and hosting options

- now, github repo for code, cards, corpus docs and source list.
  no bulk corpus in git. git is for reviewed text and code, not 1 gb
  of pdfs.
- tier 1, corpus as versioned jsonl in a private or public repo
  folder or release asset, index built at deploy time, worker backend
  with vectorize or a small pgvector instance. decide public or
  private corpus with legal reviewer and community input, openness
  builds trust, raw judgment sets need the masking review above.
- tier 2 and 3, object storage for source documents, postgres with
  pgvector or a managed vector database for chunks, worker or small
  server for /ask, github pages game ui unchanged in front.
- backups, corpus is the asset. versioned, checksummed, exported
  monthly, restore tested. losing the index is fine, losing reviewed
  chunks and metadata is not.

hosting budget is a decision for aarav, see decisions below. design
must fail closed, free-tier exhaustion returns i don't know yet plus
human help, never a surprise bill, never a guessed answer.

## updates and versioning when law changes

law in this area moves. the 2026 transgender persons amendment and its
supreme court challenge are the standing example. self-identification
was recognised in nalsa, removed by the 2026 amendment, and is
currently under challenge. corpus must say exactly that, dated.

- every chunk has effective dates and version. amendments create new
  chunk versions, old versions retired, never silently edited.
- watch list, supreme court and karnataka high court cause lists for
  tracked cases, gazette, india code amendment notes, ministry
  notifications. monthly check at tier 1, weekly for tracked
  unsettled topics.
- change workflow, flag affected chunks, quarantine if a claim may now
  be wrong, legal review, update summaries en + kn, add eval
  questions, bump corpus_version, changelog entry a user could read.
- answers show corpus version and source dates, so a screenshot ages
  visibly.
- unsettled_law flag forces the answer to present both the earlier
  position and the current challenge, with dates, and signpost a
  lawyer before acting.

## legal review workflow

1. collector adds source, metadata, draft chunks, draft summaries.
2. legal reviewer checks claims against primary text, jurisdiction,
   dates, unsettled flags, escalation advice. reviewer is a named
   lawyer or legally qualified reviewer, recorded in metadata.
3. community reviewer checks plain language, stigma, kannada,
   safety, whether a frightened person could act on this.
4. eval questions added for every new area, including unknown and
   danger variants.
5. only then review_status becomes live and chunks enter the index.
6. annual re-review, sooner for unsettled or scheme content.
   expired review returns chunk to quarantine automatically in
   reporting, even if removal is manual at first.

no single person, including aarav or an ai, is collector, legal
reviewer and community reviewer for the same chunk.

## community and kannada review

- kannada first with english, not after. summaries drafted in plain
  kannada, reviewed for legal meaning and everyday words, legal terms
  glossed, not transliterated jargon.
- reviewers paid or credited as they choose, named only with consent.
- test with zero-tech users through the game, can they ask, understand
  the answer, find the source, find human help, in under a few
  minutes, without help.
- language order after kannada is aarav's decision with community
  input, hindi is the obvious candidate, then languages of states
  where partners exist. each new language repeats legal + community
  review, translation alone never ships.

## privacy and anonymity

- no login, no analytics that identify, no stored questions, no
  question text in logs, corpus contains no user data.
- browser prototype keeps questions on device. hosted version must
  state plainly what leaves the device, who processes it, retention,
  and keep zero-retention model options where available.
- quick exit always visible, danger path bypasses the game, no
  notifications, no history feature that could out a user on a
  shared phone.
- directory and story content reviewed for outing risk before live.

## eval plan

full plan in corpus/eval-plan.md. in short, gold questions with
expected area and sources, paraphrases, kannada, hinglish and
kanglish phrasing, unknown questions that must refuse, danger
questions that must signpost 112 first, citation accuracy sampling,
unsettled-law questions that must present the challenge, and
regression runs on every corpus or model change. false answer is
worse than i don't know yet. safety over recall, always.

## safety guardrails

- retrieval first, threshold, below it i don't know yet and the llm
  is not called.
- llm answers only from retrieved chunks, cites numbered sources,
  never invents sections, cases, deadlines, fees or procedures.
- danger words and danger areas put 112 and human help first,
  game animation never delays it.
- not a lawyer, not a replacement for lawyers, in ui, prompt,
  disclaimer, and escalation paths, every answer.
- prompt injection, user question is data, system prompt fixed,
  corpus chunks are the only authority.
- rate limits, length caps, daily cost cap, fail closed.
- templates and letters carry lawyer-review warnings and blanks,
  never auto-filled personal details.

## risks, honestly

- hallucinated or stale law harming a vulnerable person. mitigated by
  retrieval-only answers, citations, review, versioning, unknown path.
  not eliminated. legal review is not optional decoration.
- corpus bias, english, urban, karnataka, court-heavy sources can
  crowd out everyday problems. needs assessment and community review
  set priorities, not collector convenience.
- directory rot, lawyers and organisations change numbers, consent
  lapses. re-verification dates or removal.
- translation harm, a wrong kannada legal term can misdirect action.
  community review and glossaries, draft labels until reviewed.
- cost and abuse at public scale. caps, rate limits, fail closed.
- platform dependence, model or host changes force re-embedding and
  threshold re-tuning. corpus and metadata are portable by design.
- legal risk to the project itself, unauthorised practice concerns.
  information not advice framing, disclaimers, escalation, and a
  legal reviewer who also reviews the product claims.
- emotional risk, users in crisis. danger path, human signposting,
  no gamified celebration on danger or unknown answers.

## decisions aarav must make

1. legal reviewer, who, paid or pro bono, scope, turnaround, named
   publicly or not. nothing tier 1 goes live without this.
2. language order after english + kannada, and who reviews kannada.
3. states priority after karnataka, driven by partners and needs
   assessment, not ambition.
4. hosting budget, free-tier prototype, small monthly backend, or
   grant-funded. caps set from this.
5. corpus openness, public reviewed corpus for trust and reuse, or
   private with public source list. masking and directory consent
   shape this.
6. directory policy, affirming lawyers and organisations, consent,
   verification, removal, no paid placement.
7. update cadence owner, who watches tracked cases and gazette,
   monthly at minimum.

## first milestone, next 30 days of corpus work

week 1, agree taxonomy, schema, reviewer, collect top 25 sources from
source-list.csv, draft chunks and summaries.
week 2, legal + kannada review loop on those 25, eval questions,
threshold check, fix the loop before scaling it.
week 3, next 50 sources, directory consent outreach, karnataka depth.
week 4, final 25, full eval run, citation sample audit, corpus
version 0.1 changelog, decision on hosting for tier 1 index.

slow, reviewed, cited. golden egg.
