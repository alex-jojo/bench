# Historical single-response selection results

The results below used the earlier structured JSON case prompts. Qwen3-4B was evaluated on the same 576 cases per condition, using a matching per-case sampling seed, thinking enabled, temperature 0.6, top-p 0.95, top-k 20 and a 4,096-token output limit. The table counts exact matches, including invalid and truncated responses in the denominator.

| Environment | Direct | Given rules |
| --- | ---: | ---: |
| GB | 1/144 | 144/144 |
| PR | 0/144 | 142/144 |
| MR | 2/144 | 144/144 |
| OL | 0/144 | 144/144 |
| **All** | **3/576 (0.52%)** | **574/576 (99.65%)** |
