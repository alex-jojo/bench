# Skill version decisions

## December 28, 2026

### Qwen3-4B coverage completion

The [baseline manifest](4b%20skill/coverage.json) and [SkillState L2 manifest](4b%20skill/skillstate/L2/coverage.json) now cover all 1,728 method and instance pairs. The earlier publication included 890 generation results and 177 reused Qwen Twenty sets. This update adds the remaining 661 frozen results from the original writer batches. All existing skill files, including the Floor Plan replacements and the repaired MR04 inputs, retain their original bytes.

| Method | Previously published | Added | Total |
| --- | ---: | ---: | ---: |
| SkillPyramid | 36 | 156 | 192 |
| SkillOpt v4 | 12 | 180 | 192 |
| SkillRefiner v5 | 35 | 157 | 192 |
| SkillState L2 | 24 | 168 | 192 |

All 156 restored SkillPyramid inputs match the published Qwen Twenty digests. SkillRefiner used instance_rules_v2. Six restored runs had partial intermediate format coverage (Boolean CO09, CO10 and OD11, Dependency W07, Multi-select GB09 and GB11). Together with CO01, seven of the 192 runs had partial intermediate coverage. All final merges passed validation. Held-out scoring is tracked separately.

## December 27, 2026

### Trace2Skill Floor Plan replacements for Qwen3-8B and Qwen3-14B

Both writers now cover all 192 Trace2Skill instances. The FP01–FP12 histories include step rewards and cumulative progress. Both writers used the `success_evidence` templates from [77c46643f](https://github.com/alex-jojo/bench/commit/77c46643f10a1ec4546fc65657616ef129106745).

| Writer and manifest | Replacement batch | Frozen skills | Verified analysis requests | Successful trajectories |
| --- | --- | ---: | ---: | ---: |
| [Qwen3-8B](8b%20skill/coverage.json) | `trace2skill-fp12-evidence-8b-154-c9veDz8c` | 12 | 240 | 120 |
| [Qwen3-14B](14b%20skill/coverage.json) | `trace2skill-fp12-evidence-14b-154-zj35iINw` | 12 | 240 | 120 |

All 480 recorded requests matched their expected messages. All 240 success requests used the new prompt. Each published file matches its frozen SHA-256 digest. The [archived copies](../archives/skills/README.md) remain available for historical replay only. Held-out scores are tracked separately.

### Qwen3-4B FP07 and MR04

Use the regenerated FP07 R03 and MR04 R20 for Qwen Twenty, Qwen Merge20, SkillPyramid and Top-5. The original two files contained mixed-language text. Each replacement used the original induction request. The other nineteen files in each set retained their original bytes. The [4B manifest](4b%20skill/coverage.json) lists the previous hashes, new source runs and downstream input hashes for revision `q4-repair-fp07-mr04-9ca1b63e`.

| Replacement | Individual SHA-256 | Combined SHA-256 |
| --- | --- | --- |
| [FP07 R03](4b%20skill/qwen_twenty/dependency/FP07/individual_skills/R03.md) | `d650f269b05bfbbfe9aeec78d584597b62a2236bb9233ca7639d154d6c2e1c89` | `fb06c1d4dfee91e53d486046a968285522bcfc0a3bce08ede5de6e9434d27ff6` |
| [MR04 R20](4b%20skill/qwen_twenty/multi_select/MR04/individual_skills/R20.md) | `24f192bea7a47bcd18341e2e5e7eb9c0bf41e738c87006faf01d23245019e770` | `504d375afd4b6a05d15b28e748c9e2ed0c7bb1ee6aa72e2709b98cb599df5df7` |

The writer regenerated both Merge20 skills and both SkillPyramid trees with twelve case skills per instance. Recomputing Top-5 for all 24 cases changed eight context files. In FP07, R03 dropped out of T02, T06 and T10. In MR04, R20 remained in Q01, Q02, Q03, Q05 and Q08. The ranking stayed the same for Q03 and changed for the other four.

### Qwen3-4B prompt and format checks

The Trace2Skill check covered 3,840 analysis requests across 192 instances. All 1,920 successful training examples used the success evidence prompt, including the 120 Floor Plan successes.

Of 35 SkillRefiner v5 instances, 34 had complete intermediate format coverage. [CO01](4b%20skill/skillrefiner/boolean/CO01/FROZEN.json) had one rejected proposal out of six. Its final merge passed validation under `instance_rules_v2`. This format check is independent of held-out scoring.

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

[Commit 77c46643f](https://github.com/alex-jojo/bench/commit/77c46643f10a1ec4546fc65657616ef129106745) updated the default templates. [Commit dc975dc3e](https://github.com/alex-jojo/bench/commit/dc975dc3e3c951b5c32553a52c6a5bcff08e456f) archived the [8B](../archives/skills/2026-12-26/8b%20skill/trace2skill/coverage.json) and [14B](../archives/skills/2026-12-26/14b%20skill/trace2skill/coverage.json) outputs. Each writer retained 180 current Trace2Skill instances at that revision. The December 27 replacement runs restored the twelve missing instances for each writer.

### Other methods

The audit at `dc975dc3e` covered 3,072 published groups across the other eight methods and both writers. It found no additional legacy prompt substitution. Three Qwen3-8B SkillRefiner receipts reported partial intermediate format coverage. [PR05](8b%20skill/skillrefiner/multi_select/PR05/FROZEN.json) and [R08](8b%20skill/skillrefiner/state_prediction/R08/FROZEN.json) each had one rejected proposal. [TK09](8b%20skill/skillrefiner/state_prediction/TK09/FROZEN.json) had one rejected audit. All three final merges were valid under v5 with `instance_rules_v2`. Keep their format status separate from scoring coverage.
