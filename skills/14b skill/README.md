# 14b skill

Qwen3-14B generated these skills for 192 instances in 16 benchmark environments.
The initial snapshot was collected on 2026-12-04T14:50:46+00:00. Files are grouped by method, family and instance.

## Floor Plan process feedback

The December 25–26 run at [revision 8803b996](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142) used the 20 public training trajectories per instance with step rewards and cumulative progress. It published 93 method and instance pairs, including 12 [SkillState](skillstate/coverage.json) libraries. The [coverage record](coverage.json) identifies updated groups by `source_run`. These files record generation only.

The update covers FP01–FP12 for Qwen One, Qwen Twenty, SkillOpt and Top-5. Merge20 covers all 12. SkillPyramid excludes FP02 and FP07, and Trace2Skill excludes FP12. SkillRefiner and all excluded groups retain their previous publication status.

| Method | What it contains | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the ordered concatenation when frozen. | 192 | 0 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 192 | 0 | 0 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 181 | 0 | 11 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 190 | 0 | 2 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 192 | 0 | 0 |
| [skillpyramid](skillpyramid/) | The frozen skill tree and available task-conditioned skills generated from public case openings. | 181 | 6 | 5 |
| [bge_top5](bge_top5/) | Top-five retrieval contexts for 12 public openings per Floor Plan instance. | 12 | 0 | 0 |

A complete group contains the expected set of generated artifacts. Partial groups contain the available finished files. Coverage records generation only. The six original final methods share a plan of 1,152 groups. The 192 `qwen_twenty` groups track the intermediate trajectory skills. Top-five retrieval covers Floor Plan only. The separate [SkillState index](skillstate/coverage.json) covers 15 frozen L2 skills and their selected L1 libraries.

The family directories are `boolean`, `multi_select`, `dependency` and `state_prediction`. Instance IDs such as `R01` are local to their family.

For SkillPyramid, `pyramid/` contains the frozen instance tree. `cases/<case>/TASK_SKILL.md` contains the skill generated using that case's public opening. For the twenty-trajectory method, `individual_skills/` holds the individual texts and `SKILL.md` holds their frozen concatenation when available.

[Coverage and source runs](coverage.json) record every planned group, including missing outputs, and the SkillRefiner format status separately from scoring. [SHA-256 checksums](SHA256SUMS) cover every published file except the checksum list itself.

## December 25–26 retries

- SkillRefiner v5 generated [R12](skillrefiner_v5_instance_rules_v2/state_prediction/R12/SKILL.md) with `instance_rules_v2`. The [format receipt](skillrefiner_v5_instance_rules_v2/state_prediction/R12/FROZEN.json) and [generation record](skillrefiner_v5_instance_rules_v2/coverage.json) accompany this version. The [December 4 version](skillrefiner/state_prediction/R12/SKILL.md) remains in the original snapshot.
- SkillState generated L2 skills for [CU04](skillstate/L2/dependency/CU04/SKILL.md), [OL03](skillstate/L2/multi_select/OL03/SKILL.md) and [P12](skillstate/L2/state_prediction/P12/SKILL.md). Predict Cross selected the L1 cards for [CU04](skillstate/L1-verified/dependency/CU04/L1_LIBRARY.md), [OL03](skillstate/L1-verified/multi_select/OL03/L1_LIBRARY.md) and [P12](skillstate/L1-verified/state_prediction/P12/L1_LIBRARY.md). The [generation record](skillstate/coverage.json) gives the number of passed and unresolved cards for each instance.
