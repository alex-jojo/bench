# Boolean benchmarks with Qwen3-4B

Each condition evaluates 144 held-out cases per environment. The initial evaluation contains 1,152 submissions across MX, OD, CO and HT. Three follow-up runs each contain 288 submissions on the same cases and answer keys. OD was evaluated in the initial run only.

| Environment | Initial Direct | Revised Direct | Initial Given Rules | Revised Given Rules |
| --- | ---: | ---: | ---: | ---: |
| MX · Email priority | 35/144 | 33/144 | 132/144 | 144/144 |
| OD · Checkout promotions | 34/144 | — | 144/144 | — |
| CO · Code review routing | 37/144 | 33/144 | 129/144 | 141/144 |
| HT · Hotel booking | 34/144 | 35/144 | 132/144 | 135/144 |

| Run | Model inputs | Final submissions and scores | Counts |
| --- | --- | --- | --- |
| All four environments, initial prompts | [Prompts](baseline/prompts.jsonl) | [Scores](baseline/scores.jsonl) | [Summary](baseline/summary.json) |
| MX, deadline and urgency | [Prompts](mx/prompts.jsonl) | [Scores](mx/scores.jsonl) | [Summary](mx/summary.json) |
| CO, module and directory matching | [Prompts](co/prompts.jsonl) | [Scores](co/scores.jsonl) | [Summary](co/summary.json) |
| HT, meeting times, overnight arrivals and rail travel | [Prompts](ht/prompts.jsonl) | [Scores](ht/scores.jsonl) | [Summary](ht/summary.json) |

Join the two JSONL files within each run on `instance`, `case` and `condition`. Each prompt record includes the exact system and user messages. Each score includes the final response text, parsed label, expected label, validity, correctness, finish reason and token counts. An invalid submission counts as incorrect. The summary reports counts for each condition, including invalid submissions and responses that reached the generation limit.

The runs used Qwen3-4B served by vLLM with thinking enabled, a maximum of 8,192 generated tokens, temperature 0.6, top-p 0.95 and top-k 20. The initial run started at concurrency 12 and resumed at 32 with 137 responses already recorded. Each follow-up used concurrency 32.

## Case review

The revised Given Rules prompts recovered 12 of the 12 previous MX errors, 14 of the 15 previous CO errors and 10 of the 12 previous HT errors. Two previously correct CO cases and seven previously correct HT cases became incorrect.

The [prompt examples](prompt-examples/) show the revised wording on actual cases. The initial HT review includes the complete prompts and scored choices for the [12 Given Rules errors](baseline/HT-given-rules-12-incorrect.md) and the [110 Direct errors](baseline/HT-direct-110-incorrect.md).
