# Skill version decisions

## December 26, 2026

### Qwen3-8B Floor Plan FP08

Use the [regenerated R14](8b%20skill/qwen_twenty/dependency/FP08/individual_skills/R14.md) from `fp-retry31-fpr26c81-r14` for Qwen Twenty and every method that consumes its twenty skills. The original R14 contained mixed-language text. The other nineteen files are byte-identical to their originals.

| Method | Verified input |
| --- | --- |
| [Qwen Twenty](8b%20skill/qwen_twenty/dependency/FP08/SKILL.md) | Combined file with the regenerated R14 |
| [Qwen Merge20](8b%20skill/qwen_merge20/dependency/FP08/SKILL.md) | The existing retry used this same combined file |
| [SkillPyramid](8b%20skill/skillpyramid/dependency/FP08/) | The existing retry used these same twenty leaves |
| [Top-5](8b%20skill/bge_top5/dependency/FP08/) | Recomputed from the same twenty leaves with Qwen3-Embedding-0.6B and the original twelve public openings |

The Top-5 selections and their order stayed identical for T01–T12. R14 stayed outside the top five for every opening. All twelve context files matched the previous SHA-256 digests, so the existing Top-5 evaluation inputs remain valid. Qwen Twenty requires the corrected combined file. Keep any scores for the earlier combined file separate.

| File | SHA-256 |
| --- | --- |
| Regenerated R14 | `41870af0870d060b197d17674d70ff0b85339fd83b79ba4f66ed6909b1cfbfd2` |
| Current combined skill | `8ab3f8ce479e7aafcdaaa6fc4b99367770a7a40a919fed935f5a8376dc5f3f24` |
| [Archived combined skill](../archives/skills/2026-12-26/8b%20skill/qwen_twenty/dependency/FP08/SKILL.md) | `0069aa4c629fdccaefc7e7e1f6030f6492b068076edd75137e5b4323a159fa15` |

The [8B manifest](8b%20skill/coverage.json) records the source batches and retrieval hashes. The [archive](../archives/skills/2026-12-26/8b%20skill/qwen_twenty/coverage.json) preserves the previous publication for replay.

### Trace2Skill on Qwen3-8B and Qwen3-14B

The initial success-evidence runs used the earlier Floor Plan histories. The later FP01–FP12 runs used updated histories with the legacy success prompt. The manifests had labeled all 24 outputs `success_evidence`. A check of all 240 success requests confirmed the legacy prompt.

[Commit 77c46643f](https://github.com/alex-jojo/bench/commit/77c46643f10a1ec4546fc65657616ef129106745) updated the default templates. [Commit dc975dc3e](https://github.com/alex-jojo/bench/commit/dc975dc3e3c951b5c32553a52c6a5bcff08e456f) archived the [8B](../archives/skills/2026-12-26/8b%20skill/trace2skill/coverage.json) and [14B](../archives/skills/2026-12-26/14b%20skill/trace2skill/coverage.json) outputs. Each writer retained 180 current Trace2Skill instances at that revision. The 24 replacements need both the updated Floor Plan histories and the `success_evidence` prompt. Verify the actual requests before counting the replacements as current.

### Other methods

The audit at `dc975dc3e` covered 3,072 published groups across the other eight methods and both writers. It found no additional legacy prompt substitution. Three Qwen3-8B SkillRefiner receipts reported partial intermediate format coverage. [PR05](8b%20skill/skillrefiner/multi_select/PR05/FROZEN.json) and [R08](8b%20skill/skillrefiner/state_prediction/R08/FROZEN.json) each had one rejected proposal. [TK09](8b%20skill/skillrefiner/state_prediction/TK09/FROZEN.json) had one rejected audit. All three final merges were valid under v5 with `instance_rules_v2`. Keep their format status separate from scoring coverage.
