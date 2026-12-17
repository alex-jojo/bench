# 8b skill

Qwen3-8B generated these skills for 192 instances in 16 benchmark environments.
Files are grouped by method, family and instance.

The original snapshot dates to December 3, 2026. On December 17, 2026 (UTC+8), Qwen3-8B regenerated all 192 [qwen_one](qwen_one/) skills at benchmark revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd). Each skill comes from a single prompt containing 20 public training trajectories for that instance.

As of 19:16 on December 17, 2026 (UTC+8), all 192 [qwen_twenty](qwen_twenty/) instances have 20 individual trajectory skills and their ordered concatenation. Qwen3-8B generated 191 of these sets at revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd). For W02, the model regenerated R15 and reused the other 19 skills. State Prediction R08 retains its December 3 set.

The [qwen_merge20](qwen_merge20/) summaries cover 186 instances at the December 17 revision. State Prediction Q02, Q08, R02, R08 and R11 retain their December 3 summaries. R05 has no published summary.

On December 17, 2026 (UTC+8), Qwen3-8B regenerated eight [SkillOpt](skillopt/) skills using the [instance_rules_v4 prompts](https://github.com/alex-jojo/bench/blob/80305b8bfd66e09b5534accbac29e93cc3f751d2/baselines/skillopt_bench/instance_prompts.py). The batch covered MX01, MX02, GB01, GB02, W01, W02, P01 and P02 with 20 public training trajectories each. The other 184 SkillOpt files retain their original versions. This batch did not include held-out evaluation.

| Method | What it contains | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the ordered concatenation when frozen. | 192 | 0 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 191 | 0 | 1 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 169 | 0 | 23 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 191 | 0 | 1 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 192 | 0 | 0 |
| [skillpyramid](skillpyramid/) | The frozen skill tree and available task-conditioned skills generated from public case openings. | 178 | 3 | 11 |

A complete group contains the expected set of generated artifacts. Partial groups contain the available finished files. Coverage reflects generation only. Model-authored text can contain incorrect rules.

The family directories are `boolean`, `multi_select`, `dependency` and `state_prediction`. Instance IDs such as `R01` are local to their family.

For SkillPyramid, `pyramid/` contains the frozen instance tree; `cases/<case>/TASK_SKILL.md` contains the skill generated using that case's public opening. For the twenty-trajectory method, `individual_skills/` holds the individual texts and `SKILL.md` holds their frozen concatenation when available.

[Coverage and source runs](coverage.json) record every planned group, including missing outputs, and the SkillRefiner format status separately from scoring. [SHA-256 checksums](SHA256SUMS) cover every published file except the checksum list itself.
