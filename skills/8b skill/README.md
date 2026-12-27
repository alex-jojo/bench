# Qwen3-8B skills

All nine methods cover all 192 instances. [Trace2Skill](trace2skill/) uses `success_evidence` throughout. The writer used updated training histories for [FP01](trace2skill/dependency/FP01/SKILL.md) through [FP12](trace2skill/dependency/FP12/SKILL.md). The [archived versions](../../archives/skills/2026-12-26/8b%20skill/trace2skill/coverage.json) used the legacy success prompt.

The initial run at [revision 8d84c58e](https://github.com/alex-jojo/bench/commit/8d84c58e4b4f655d786fe5dfdda71dc5250cdc95) supplied 177 of the current Trace2Skill files. A retry supplied [CU02](trace2skill/dependency/CU02/SKILL.md), [GB12](trace2skill/multi_select/GB12/SKILL.md) and [OL11](trace2skill/multi_select/OL11/SKILL.md).

The [SkillState index](skillstate/README.md) links the drafts and selections for each [frozen L2 policy](skillstate/L2/README.md). Its [checksums](skillstate/SHA256SUMS) are separate from the [baseline checksums](SHA256SUMS).

## Selecting an input

Use `<method>/<family>/<instance>/SKILL.md` for [Qwen One](qwen_one/), [Qwen Twenty](qwen_twenty/), [Qwen Merge20](qwen_merge20/), [SkillOpt](skillopt/), [SkillRefiner](skillrefiner/) and [Trace2Skill](trace2skill/). Qwen Twenty also includes twenty individual skills. SkillRefiner uses the v5 pipeline with `instance_rules_v2` and a matching `FROZEN.json`. Trace2Skill uses `success_evidence`.

[Top-5 retrieval](bge_top5/) and [SkillPyramid](skillpyramid/) use `<method>/<family>/<instance>/cases/<case>/TASK_SKILL.md`. Each complete instance has twelve case files. Use [SkillState L2](skillstate/L2/) for the frozen policy and [the selected L1 libraries](skillstate/L1-verified/) to inspect the evidence.

The [coverage file](coverage.json) lists the eight baseline methods. Each group points to its source run. The `published_instances` field on a source run identifies the members retained here, even when the original batch completed more instances. Count groups once by method, family and instance. Format status describes the generation process. Held-out scores are recorded separately.

## Floor Plan

The writer regenerated all twelve Trace2Skill files in `trace2skill-fp12-evidence-8b-154-c9veDz8c`. The [version record](../VERSION_NOTES.md) describes the checks on the actual requests.

All nine methods cover FP01–FP12 using twenty training trajectories per instance with step rewards and cumulative progress from [revision 8803b996](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142).

[FP01 SkillRefiner](skillrefiner/dependency/FP01/SKILL.md) uses the updated training histories. FP01, FP02, FP05, FP06 and FP09 reused verified summaries, proposals and audits from the updated run with JSON Schema decoding for the final merge.

For FP08, [Qwen Twenty](qwen_twenty/dependency/FP08/SKILL.md), [Merge20](qwen_merge20/dependency/FP08/SKILL.md), [SkillPyramid](skillpyramid/dependency/FP08/) and [Top-5](bge_top5/dependency/FP08/) use the same twenty files, including the [regenerated R14](qwen_twenty/dependency/FP08/individual_skills/R14.md). The Top-5 refresh preserved all twelve case files. See the [version record](../VERSION_NOTES.md) for hashes and replay details.

Use the [archive](../../archives/skills/README.md) for historical replay.
