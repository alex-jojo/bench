# 8b skill

Qwen3-8B generated these skills for 192 instances in 16 benchmark environments.
The Boolean batch for instances 02–12 was refreshed on 2026-12-02. Coverage lists the snapshot time for each source run. Files are grouped by method, family and instance.

| Method | What it contains | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the ordered concatenation when frozen. | 184 | 8 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 184 | 0 | 8 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 133 | 0 | 59 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 151 | 0 | 41 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 192 | 0 | 0 |
| [skillpyramid](skillpyramid/) | The frozen skill tree and available task-conditioned skills generated from public case openings. | 159 | 6 | 27 |

A complete group contains the expected set of generated artifacts. Partial groups contain the available finished files. Coverage reflects generation only. Model-authored text can contain incorrect rules.

The family directories are `boolean`, `multi_select`, `dependency` and `state_prediction`. Instance IDs such as `R01` are local to their family.

For SkillPyramid, `pyramid/` contains the frozen instance tree; `cases/<case>/TASK_SKILL.md` contains the skill generated using that case's public opening. For the twenty-trajectory method, `individual_skills/` holds the individual texts and `SKILL.md` holds their frozen concatenation when available.

[Coverage and source runs](coverage.json) record every planned group, including missing outputs, and the SkillRefiner format status separately from scoring. [SHA-256 checksums](SHA256SUMS) cover every published file except the checksum list itself.
