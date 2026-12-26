# corpus collection log

## v0.1 first batch, 2026-12-26

honest start. this is not a 1 gb dataset, not legal-reviewed, and not
live. it is 50 sources and 55 draft chunks in three separate
collections, with licence basis recorded per chunk, so the pipe from
source to cited chunk exists before scale does.

actual sizes, measured on disk. collection bytes are `chunks.jsonl`
plus `sources.json` only.

| collection | sources | chunks | chunks.jsonl | sources.json | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| legal | 28 | 33 | 70,320 bytes | 21,792 bytes | 92,112 bytes |
| history | 12 | 12 | 26,363 bytes | 9,875 bytes | 36,238 bytes |
| culture | 10 | 10 | 21,564 bytes | 8,059 bytes | 29,623 bytes |
| all | 50 | 55 | 118,247 bytes | 39,726 bytes | 157,973 bytes |

157,973 bytes is 0.158 mb. average chunk is 2,150 bytes of jsonl,
metadata included. gzipped, the three chunk files together are
18,566 bytes, because draft metadata repeats a lot. the downloadable
pack plan and the maths to 1 gb are in `pack-manifest.json`. short
version: embeddings model about 135 mb and an optional small llm
about 270 mb at the brief's estimates, then roughly 1,276 bytes per
chunk for compressed text plus an int8 384-dimension vector, so a
1 gib pack implies on the order of 524,000 reviewed chunks. v0.1 has
55. the gap is reviewed collection, not compression.

flags in this batch: 8 unsettled-law chunks, 9 danger-relevant
chunks, 10 permission-needed metadata-only chunks. every chunk is
`review_status: draft`, english only, kannada summary not started.

## what is in each collection

- legal, 33 chunks. constitution articles 14, 15, 19, 21 and 39a.
  navtej (2018), nalsa (2014), puttaswamy (2017), supriyo (2023)
  marriage and protection directions, joseph shine (2018), adult
  choice and habeas corpus line, s sushma (2021) and the nmc
  conversion-therapy misconduct route. statutes: transgender persons
  act 2019 as amended 2026, bharatiya nyaya sanhita (no section 377
  equivalent, blackmail and confinement), bnss fir/arrest/bail,
  special marriage act, hindu succession act, indian succession act
  wills, dpdp act erasure dates, hiv act 2017, mental healthcare act
  2017, domestic violence act scope limits, posh scope and gaps,
  surrogacy and art acts, it act platform routes. routes: nalsa and
  15100, tele-law, karnataka legal services, national portal for
  transgender persons, cara adoption gap, cybercrime portal.
- history, 12 chunks. section 377 colonial statute history, criminal
  tribes act 1871 and hijra policing, naz foundation (2009), koushal
  (2013), nalsa and navtej as history, the 1860 to 2018
  decriminalisation arc, public-domain translations (kama sutra
  burton 1883, arthashastra shamasastry 1915, manusmriti buhler 1886
  read critically), smile and welfare-board history, and two
  metadata-only entries, undp/government hijra reports and pride
  movement archives.
- culture, 10 chunks. kama sutra as literature from a public-domain
  translation, a kannada-first glossary placeholder, and eight
  metadata-only entries awaiting consent or licence: hijra badhai
  and gharana life, lavani and tamasha, bharatanatyam voices,
  contemporary queer literature, queer cinema, pride material,
  chosen-family stories, festivals and ritual.

## licence basis summary

- government acts, constitution and judgments: basis recorded per
  chunk following the corpus plan, copyright act 1957 section
  52(1)(q) as the starting point, attribution kept, official portal
  url kept, no endorsement implied. chunk text is our own plain
  explainer in every v0.1 legal chunk, not bulk copied legal text,
  which keeps this batch clean while exact excerpt policy is set.
- government portals and programmes: route signposted and summarised
  in our own words, portal linked, forms not republished.
- public-domain translations: burton 1883, shamasastry 1915 and
  buhler 1886, recorded as public domain with edition verification
  still owed before any excerpt is added. no excerpt is in v0.1.
- own explainers: original text for queer kanoon. the project licence
  for own text is still aarav's decision to record.
- discovery only: naz foundation history cites indian kanoon as a
  discovery portal under its terms, to be verified on the official
  court site. no bulk scraping anywhere in this batch.
- metadata-only, permission needed: 10 chunks, listed below. no
  third-party text or images copied. these are quarantined from live
  answers by `permission_needed: true` and `text_basis:
  metadata-only`.

## blockers

1. legal review. there is no legal reviewer yet. every chunk is
   draft, including dates and section references a reviewer must
   check against primary text: dpdp commencement dates, tele-law
   number and eligibility, nmc circular date and text, bnss and bns
   section mapping for blackmail, confinement, fir and bail,
   surrogacy/art eligibility categories, adoption rules after
   supriyo. nothing here goes live without that sign-off.
2. deep links. urls are official portal urls from `source-list.csv`,
   plus public-domain and archive portals for history and culture,
   all marked unverified at deep-link level in `url_status`. a human
   must open each portal, confirm the document, and record the real
   document url before excerpt collection.
3. kannada. no kannada summaries yet. they need a kannada-speaking
   community reviewer, not machine translation.
4. unsettled law watch. trans id and discrimination coverage after
   the 2026 amendment, trans marriage, dpdp start dates and
   surrogacy/art eligibility can move. flagged chunks need a dated
   re-check before any release and on a watch cadence after.
5. permission-needed list. undp/government hijra community reports
   (identify exact report and licence), pride movement archives and
   photographs, hijra badhai and gharana accounts (consented
   community voices), lavani and tamasha scholarship and recordings,
   bharatanatyam dancer interviews and images, contemporary queer
   literature excerpts (publisher or author permission), queer
   cinema stills, posters and reviews, chosen-family personal
   stories, festival and ritual accounts. metadata only until each
   permission is recorded.
6. public-domain editions. confirm the exact burton, shamasastry and
   buhler editions and their status in india before adding excerpts,
   and attach scholarly context, especially for manusmriti.
7. model sizes in the pack manifest are estimates from the brief,
   not measured downloads. verify the real q8 embeddings file and any
   q4 llm file, licence and language quality before publishing pack
   sizes to users.

## next steps toward 1 gb, in order

1. name a legal reviewer and a kannada community reviewer. review
   these 55 chunks first and fix the loop while it is small.
2. verify portal deep links and retrieve primary texts for the 28
   legal sources. add short cited excerpts where the licence basis
   allows, keeping our plain summary as a separate field.
3. finish tier 1: the 100 sources in `source-list.csv`, a few
   thousand reviewed chunks, eval questions per area including
   unknown and danger sets.
4. karnataka depth: state schemes, high court protection orders,
   district legal services directory with consent and re-verification
   dates. then other states by community demand.
5. permission outreach for the culture and history metadata-only
   list, paid or credited as contributors choose.
6. build the pack pipeline from `pack-manifest.json`: shards by
   collection, language and area, int8 vectors, sha256 per shard,
   lazy download, service worker and opfs storage, atomic version
   swaps. measure real model files first.
7. scale only as fast as review: full statutes with amendment
   history, judgment sets per topic, gazette notifications, scheme
   guidelines and forms, more languages in an order aarav chooses.
   at roughly 1,276 bytes per chunk in the pack, 100,000 reviewed
   chunks is about 128 mb of dataset and vectors, and 1 gib of pack
   is about 524,000 chunks. that is years of reviewed work or a
   funded team, and saying so plainly is part of the product.
