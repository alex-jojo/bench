# Qwen3-14B skills

All nine methods cover the twelve Floor Plan instances. SkillRefiner also covers [state prediction R12](skillrefiner/state_prediction/R12/SKILL.md), bringing its total to 13. SkillState also covers [CU04](skillstate/L2/dependency/CU04/SKILL.md), [OL03](skillstate/L2/multi_select/OL03/SKILL.md) and [P12](skillstate/L2/state_prediction/P12/SKILL.md), bringing its total to 15.

Other instances are unpublished for this version. See the [SkillState manifest](skillstate/coverage.json), [collection checksums](SHA256SUMS) and [archive](../../archives/skills/README.md).

## Selecting an input

Use `<method>/<family>/<instance>/SKILL.md` for [Qwen One](qwen_one/), [Qwen Twenty](qwen_twenty/), [Qwen Merge20](qwen_merge20/), [SkillOpt](skillopt/), [SkillRefiner](skillrefiner/) and [Trace2Skill](trace2skill/). Qwen Twenty also includes twenty individual skills. SkillRefiner uses the v5 pipeline with `instance_rules_v2` and a matching `FROZEN.json`. Trace2Skill uses `success_evidence`.

[Top-5 retrieval](bge_top5/) and [SkillPyramid](skillpyramid/) use `<method>/<family>/<instance>/cases/<case>/TASK_SKILL.md`. Each complete instance has twelve case files. Use [SkillState L2](skillstate/L2/) for the frozen policy and [the selected L1 libraries](skillstate/L1-verified/) to inspect the evidence.

The [coverage file](coverage.json) lists the eight baseline methods. Each group points to its source run. The `published_instances` field on a source run identifies the members retained here, even when the original batch completed more instances. Count groups once by method, family and instance. Format status describes the generation process. Held-out scores are recorded separately.

## Floor Plan

All nine methods cover FP01–FP12 using twenty training trajectories per instance with step rewards and cumulative progress from [revision 8803b996](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142).

For FP02, SkillPyramid reused the tree and eleven validated task skills from this run and regenerated [T11](skillpyramid/dependency/FP02/cases/T11/TASK_SKILL.md).
