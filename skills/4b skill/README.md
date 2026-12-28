# Qwen3-4B skills

All nine methods cover all 192 instances and include Floor Plan FP01–FP12 with step rewards and cumulative progress. Use the [baseline manifest](coverage.json) and [SkillState L2 manifest](skillstate/L2/coverage.json) to look up an exact family and instance.

| Method | Boolean | Dependency | Multi-select | State prediction | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Qwen One](qwen_one/) | 48 | 48 | 48 | 48 | 192 |
| [Qwen Twenty](qwen_twenty/) | 48 | 48 | 48 | 48 | 192 |
| [Qwen Merge20](qwen_merge20/) | 48 | 48 | 48 | 48 | 192 |
| [Top-5 retrieval](bge_top5/) | 48 | 48 | 48 | 48 | 192 |
| [SkillPyramid](skillpyramid/) | 48 | 48 | 48 | 48 | 192 |
| [SkillOpt v4](skillopt/) | 48 | 48 | 48 | 48 | 192 |
| [SkillRefiner v5 (`instance_rules_v2`)](skillrefiner/) | 48 | 48 | 48 | 48 | 192 |
| [Trace2Skill (`success_evidence`)](trace2skill/) | 48 | 48 | 48 | 48 | 192 |
| [SkillState L2](skillstate/) | 48 | 48 | 48 | 48 | 192 |

## Selecting a skill

- For Qwen One, Qwen Twenty, Qwen Merge20, SkillOpt, SkillRefiner and Trace2Skill, use `<method>/<family>/<instance>/SKILL.md`. Qwen Twenty also provides twenty individual files in `individual_skills/`.
- For Top-5 and SkillPyramid, use `<method>/<family>/<instance>/cases/<case>/TASK_SKILL.md`. Each published instance has twelve cases. SkillPyramid also includes the frozen tree in `pyramid/`.
- Use [SkillState L2](skillstate/L2/) for the final policy. The [SkillState index](skillstate/README.md) links to the draft and selected L1 cards.

## Provenance

The generation plan `write-4b-890-w4c0fd7a26` covered 890 method and instance pairs at [revision 0fd447ba](https://github.com/alex-jojo/bench/commit/0fd447ba8612fa61e8dd14e8cdcb62085ea2fea1). Its 886 original successes and four successful replacements cover the full plan. The 177 additional Qwen Twenty inputs were checked against the current training histories and prompts. One of those inputs, MR04, has a regenerated R20. The first publication covered these 1,067 pairs. The restored set adds 661 previously completed pairs from four writer batches, bringing coverage to 1,728 distinct method and instance pairs.

The [version record](../VERSION_NOTES.md) identifies the corrected FP07 and MR04 inputs and their downstream results. Trace2Skill used the [success evidence templates](https://github.com/alex-jojo/bench/commit/77c46643f10a1ec4546fc65657616ef129106745) for all 192 instances. The [CO01 SkillRefiner receipt](skillrefiner/boolean/CO01/FROZEN.json) records one rejected intermediate proposal and a valid final merge.

These counts measure generation coverage. This release includes no held-out scores. Verify the [baseline checksums](SHA256SUMS) and [SkillState checksums](skillstate/SHA256SUMS) from their respective directories. The [December 4 snapshot](../../archives/skills/2026-12-04/4b%20skill/) remains available for historical replay.
