# schema v0.1 notes

what changed in `schema.json` for the first corpus batch, 2026-12-26.
existing required fields and enums were kept; additions only, so the
seed cards and the example chunk still validate in shape.

- `collection`, required, enum `legal`, `history`, `culture`. the
  separation is the point. only `legal` may ground a legal claim.
  history and culture chunks carry `legal_area: history` or
  `legal_area: culture` (both added to that enum) so a legal-area
  filter cannot silently pull them into a legal answer.
- `source_type` gained `public-domain-text`, `archive`,
  `open-access-scholarship`, `government-report` and
  `international-report` for the history and culture collections.
- `title` mirrors `title_en` in v0.1, `source_id` points at the
  collection `sources.json` entry, `url_status` records portal versus
  deep link and verified versus unverified, `text_basis` is
  `own-explainer`, `short-excerpt` or `metadata-only`, and
  `permission_needed` quarantines a chunk from live answers until a
  licence or permission is recorded.
- every v0.1 chunk is `review_status: draft` with null legal and
  community reviewers. that is honest, not a placeholder to forget.
  nothing moves to `live` without a named legal reviewer for legal
  chunks and community review for plain language and kannada.
- `plain_summary_kn` and `title_kn` are null in v0.1 and
  `translation_status` is `not-started`. kannada summaries are written
  or reviewed by a kannada-speaking community reviewer, never machine
  translated into the corpus unreviewed.
