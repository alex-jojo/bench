# 14b skill

Qwen3-14B generated these skills for 192 instances in 16 benchmark environments.
This snapshot was collected on 2026-12-02T16:25:56+00:00. Files are grouped by method, family and instance.

| Method | What it contains | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the ordered concatenation when frozen. | 155 | 37 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 153 | 0 | 39 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 23 | 0 | 169 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 25 | 0 | 167 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 131 | 0 | 61 |
| [skillpyramid](skillpyramid/) | The frozen skill tree and available task-conditioned skills generated from public case openings. | 16 | 4 | 172 |

A complete group contains the expected set of generated artifacts. Partial groups contain the available finished files. Coverage records generation only. The six final methods share a plan of 1,152 groups. The 192 `qwen_twenty` groups track the intermediate trajectory skills.

The family directories are `boolean`, `multi_select`, `dependency` and `state_prediction`. Instance IDs such as `R01` are local to their family.

For SkillPyramid, `pyramid/` contains the frozen instance tree. `cases/<case>/TASK_SKILL.md` contains the skill generated using that case's public opening. For the twenty-trajectory method, `individual_skills/` holds the individual texts and `SKILL.md` holds their frozen concatenation when available.

[Coverage and source runs](coverage.json) record every planned group, including missing outputs, and the SkillRefiner format status separately from scoring. [SHA-256 checksums](SHA256SUMS) cover every published file except the checksum list itself.
