# sol high

gpt-6.2-sol with high reasoning authored skills for the first instance in each of the 16 benchmark environments. This publication snapshot was collected on 2026-12-03T08:50:48+00:00. Files follow `<method>/<family>/<instance>/`.

| Method | Artifact | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill from all twenty training trajectories. | 16 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per trajectory and their ordered concatenation. | 16 | 0 | 0 |
| [trace2skill](trace2skill/) | The final instance skill from Trace2Skill. | 1 | 0 | 15 |
| [skillrefiner](skillrefiner/) | The selected SkillRefiner v5 skill and its native format receipt. | 2 | 0 | 14 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill with task replay disabled. | 16 | 0 | 0 |
| [skillpyramid](skillpyramid/) | The frozen instance tree and available task-conditioned skills. | 4 | 6 | 6 |

The benchmark used the original Qwen induction message bodies with the Sol writer. The method keys match the Qwen collections. Each trajectory set stores individual texts in `individual_skills/` and their frozen concatenation in `SKILL.md`.

SkillPyramid stores native levels, node metadata and the tree report in `pyramid/`. The `cases/<case>/TASK_SKILL.md` files use the public case opening. Partial groups contain the finished artifacts available at the snapshot time. Coverage describes generation. SkillRefiner format status is recorded separately from scoring.

[Coverage](coverage.json) records the publication status of each group. [SHA-256 checksums](SHA256SUMS) cover every published file except the checksum list itself.
