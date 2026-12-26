# retrieval eval

model, Xenova/multilingual-e5-small q8, query:/passage: prefixes,
chunks = card title+short, each point, kannada title+short, example
questions per card, out-of-scope prototypes.

main set 36 questions en/kn/near misses including successor startup
unknown: unknown max score 0.841, known min 0.867, threshold 0.85
and 0.86 both 36/36.

held-out 22 paraphrases + corpus gaps adoption/surrogacy/divorce/
blackmail: 19/22 at 0.86, 18/22 at 0.85. misses near boundary.
threshold shipped 0.855. llm only sees matched cards and must say
i don't know yet if corpus does not answer, second guardrail.

heldout.json is the held-out set. rerun before any corpus or model
change, add eval questions for every new legal area first.
