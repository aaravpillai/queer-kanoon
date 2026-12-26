# legal collection

the only collection that may ground a legal claim in an answer.

- `chunks.jsonl`, one chunk per line, schema in `../../schema.json`.
- `sources.json`, metadata for every source behind the chunks.
- v0.1 first batch, 2026-12-26. 28 sources, 33 chunks, all
  `review_status: draft`. there is no legal reviewer yet, so nothing
  here is live and nothing here is legal advice.
- chunk text is our own plain explainer of the cited constitution
  article, statute, judgment or government route, not bulk copied
  legal text. licence basis is recorded per chunk. urls are official
  portal urls from `../../source-list.csv`; deep links are unverified
  and must be confirmed by a human before collection goes further.
- unsettled law is flagged, not smoothed over. self-identification was
  recognised in nalsa (2014), removed by the transgender persons
  amendment act 2026, and is currently under supreme court challenge.
  chunks touching trans id, trans discrimination, marriage for trans
  people, dpdp start dates and surrogacy/art eligibility carry
  `unsettled_law: true` and must present both positions with dates.
- danger-relevant chunks carry `danger_relevant: true` and an
  escalation note. 112 in danger, free legal aid 15100.
- history and culture live in their own collections and must never be
  cited as law. if a legal answer needs historical context, it cites
  the legal chunk for the claim and may link the history chunk as
  context, labelled as history.
