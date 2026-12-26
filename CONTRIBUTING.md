# contributing

queer kanoon is a legal assistant, not a lawyer, and not a
replacement for lawyers. contributions must keep that line clear.

## ground rules

- cite everything. every legal claim needs a source url, date,
  jurisdiction and authority level. see `corpus/schema.json`.
- no invented law. if the corpus does not support an answer, the
  correct answer is "i don't know yet" plus human signposting.
- unsettled law stays unsettled, dated, both sides shown.
- danger first. anything about immediate safety signposts 112
  before any other content. free legal aid is 15100.
- plain language, english + kannada first. kannada is draft until
  community review; say so.
- no personal data. never commit names, case details, questions
  from users, or anything that could out someone.
- accessibility: large readable type, no italics, high contrast,
  works for people with zero tech background.

## corpus contributions

read `corpus/README.md` first. no metadata, no index. community
work only with permission or an open licence; unclear licence
means quarantine, not merge. legal review and kannada community
review are required before tier 1 material goes live.

## code contributions

- keep the live prototypes working: `index.html` and `ask/`.
- retrieval changes need eval results from `eval/` in the pr.
- false answers are worse than "i don't know yet". tune for
  safety over recall.
