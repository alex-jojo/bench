# 4b skill

Qwen3-4B produced these skill artifacts for 192 instances across 16 benchmark environments.
The collection was exported on 2026-12-02T16:21:24+00:00. Paths follow `<method>/<family>/<instance>/`.

| Method | Artifact | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the frozen ordered concatenation when available. | 188 | 4 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 175 | 0 | 17 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 157 | 0 | 35 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 192 | 0 | 0 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 173 | 0 | 19 |
| [skillpyramid](skillpyramid/) | The frozen instance tree and the available task-conditioned skills. | 145 | 10 | 37 |
| [bge_top5](bge_top5/) | Per-case retrieval context assembled from the Qwen3-4B trajectory skills. | 188 | 0 | 4 |

A complete group contains all expected skill artifacts. Partial groups contain the finished artifacts available for that group.

For the twenty-trajectory method, `individual_skills/` contains the individual texts. The frozen concatenation is `SKILL.md`.
SkillPyramid uses `pyramid/` for the frozen instance tree and `cases/<case>/TASK_SKILL.md` for task-conditioned skills.
The top-five method uses the same case path for the assembled retrieval context.

The pooled Workshop and Floor Plan skills use the context-budget rerun. It preserved all twenty input trajectories.

[Coverage and source runs](coverage.json) document availability and the SkillRefiner v5 format status. [SHA-256 checksums](SHA256SUMS) cover all published artifacts.
