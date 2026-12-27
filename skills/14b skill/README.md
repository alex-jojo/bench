# Qwen3-14B skills

All nine methods cover all 192 instances. [Trace2Skill](trace2skill/) uses `success_evidence` throughout. The writer used updated training histories for [FP01](trace2skill/dependency/FP01/SKILL.md) through [FP12](trace2skill/dependency/FP12/SKILL.md). The [archived versions](../../archives/skills/2026-12-26/14b%20skill/trace2skill/coverage.json) used the legacy success prompt.

The [baseline manifest](coverage.json) lists 1,536 groups. The [SkillState manifest](skillstate/coverage.json) lists 192 frozen L2 policies and their selected L1 libraries.

## W06 retrieval

The [W06 Twenty set](qwen_twenty/dependency/W06/SKILL.md) includes the regenerated [R03](qwen_twenty/dependency/W06/individual_skills/R03.md). The [merged skill](qwen_merge20/dependency/W06/SKILL.md), [SkillPyramid](skillpyramid/dependency/W06/) and [Top-5 contexts](bge_top5/dependency/W06/cases/) all use this set. On December 26, Qwen3-Embedding-0.6B ranked the twenty skills again for all twelve public case openings. The five selected IDs and their order stayed the same for each case. All twelve context files matched their previous SHA-256 digests.

See the [collection checksums](SHA256SUMS) and [archive](../../archives/skills/README.md).

## Selecting an input

Use `<method>/<family>/<instance>/SKILL.md` for [Qwen One](qwen_one/), [Qwen Twenty](qwen_twenty/), [Qwen Merge20](qwen_merge20/), [SkillOpt](skillopt/), [SkillRefiner](skillrefiner/) and [Trace2Skill](trace2skill/). Qwen Twenty also includes twenty individual skills. SkillRefiner uses the v5 pipeline with `instance_rules_v2` and a matching `FROZEN.json`. Trace2Skill uses `success_evidence`.

[Top-5 retrieval](bge_top5/) and [SkillPyramid](skillpyramid/) use `<method>/<family>/<instance>/cases/<case>/TASK_SKILL.md`. Each complete instance has twelve case files. Use [SkillState L2](skillstate/L2/) for the frozen policy and [the selected L1 libraries](skillstate/L1-verified/) to inspect the evidence.

The [coverage file](coverage.json) lists the eight baseline methods. Each group points to its source run. The `published_instances` field on a source run identifies the members retained here, even when the original batch completed more instances. Count groups once by method, family and instance. Format status describes the generation process. Held-out scores are recorded separately.

## Floor Plan

The writer regenerated all twelve Trace2Skill files in `trace2skill-fp12-evidence-14b-154-zj35iINw`. The [version record](../VERSION_NOTES.md) describes the checks on the actual requests.

All nine methods cover FP01–FP12 using twenty training trajectories per instance with step rewards and cumulative progress from [revision 8803b996](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142).

For FP02, SkillPyramid reused the tree and eleven validated task skills from this run and regenerated [T11](skillpyramid/dependency/FP02/cases/T11/TASK_SKILL.md).
