# Qwen3-14B skill fidelity reviews

GPT-6.2 Sol reviewed **4,783 units across nine methods** with the [four-dimensional Lite prompt](../../ReviewPrompt_02_Final_Skill_Set_EN_v3_lite.txt) at high reasoning effort. The 19,132 verdicts concern the fidelity of the written skills to the reference rules. Held-out solver accuracy is a separate metric.

## Browse the judge's evidence

Choose a family, then open a method in an instance row. Each family has 48 instances.

[Boolean](index/boolean.md) · [Dependency](index/dependency.md) · [Multi-select](index/multi_select.md) · [State prediction](index/state_prediction.md)

Compare the [Trace2Skill FP01 review](reviews/trace2skill/dependency/FP01.json) with the [reviewed skill](https://github.com/alex-jojo/bench/blob/cecc9b839ed978c3bffa17aa0116c6ff2aabf109/skills/14b%20skill/trace2skill/dependency/FP01/SKILL.md). In each JSON array, `review.dimensions` contains the four verdicts. Each item in `review.findings` gives the judge's `reason` and cites the supporting text by source ID. An omission may cite only the reference rule. The original examples and routing witnesses are included where supplied.

The accepted final replies contain 26,048 findings with the judge’s stated reasons. Several findings can support one verdict. All 302 replies with an empty findings array retain their four verdicts. Lite supplies no additional rationale for those replies. The archive includes only the final answers and review metadata.

## Defect rates

Each cell reports the percentage and the count of `Found` verdicts among reviews with a definite decision on that dimension. The denominator is `Found` plus `Not found in this review`. It excludes `Insufficient evidence` and `Not applicable`. Each review counts at most once per dimension. A lower rate means the judge identified the defect less often. A negative verdict does not establish that the skill is correct.

### One review per instance

| Method | Reviews | Incomplete coverage | Incorrect claim | Overgeneralization | Unresolved conflict |
| --- | ---: | ---: | ---: | ---: | ---: |
| [SkillState L2](reviews/skillstate_l2/) | 192 | 46.03% (87/189) | 81.01% (145/179) | 72.25% (138/191) | 25.27% (47/186) |
| [SkillOpt v4](reviews/skillopt/) | 192 | 39.27% (75/191) | 95.79% (182/190) | 58.29% (109/187) | 20.21% (38/188) |
| [SkillRefiner v5](reviews/skillrefiner/) | 192 | 61.05% (116/190) | 89.36% (168/188) | 61.26% (117/191) | 11.96% (22/184) |
| [Trace2Skill](reviews/trace2skill/) | 192 | 46.35% (89/192) | 96.84% (184/190) | 66.67% (124/186) | 61.96% (114/184) |
| [Qwen One](reviews/qwen_one/) | 192 | 59.69% (114/191) | 89.78% (167/186) | 60.64% (114/188) | 5.88% (11/187) |
| [Qwen Merge20](reviews/qwen_merge20/) | 192 | 54.69% (105/192) | 92.02% (173/188) | 59.02% (108/183) | 21.08% (39/185) |
| [Qwen Twenty](reviews/qwen_twenty/) | 192 | 63.35% (121/191) | 100.00% (192/192) | 92.11% (175/190) | 97.92% (188/192) |

### Task-specific reviews

| Method | Reviews | Incomplete coverage | Incorrect claim | Overgeneralization | Unresolved conflict |
| --- | ---: | ---: | ---: | ---: | ---: |
| [SkillPyramid](reviews/skillpyramid/) | 2,304 | 50.96% (503/987) | 87.60% (1,815/2,072) | 41.99% (928/2,210) | 12.43% (279/2,245) |
| [BGE Top-5](reviews/bge_top5/) | 1,135 | 50.81% (252/496) | 95.00% (1,063/1,119) | 75.30% (808/1,073) | 68.75% (748/1,088) |

SkillPyramid has one review per task. For BGE Top-5 the judge saw all five skills together in the supplied order. Tasks with the same ordered set in the same instance share one review. The 2,304 task rows map to 1,135 distinct reviews, each counted once. Coverage may depend on task facts unavailable to the judge. For example, SkillPyramid has 1,317 inconclusive coverage verdicts out of 2,304. Compare denominators alongside rates.

## Files and provenance

- [Unit scores](unit_scores.csv) lists all verdicts, finding counts, source paths, hashes and review files. Match `key` to an array entry in `review_file`. The outer `case_id` identifies the task when applicable. The nested `review.case_id` is the blinded identifier used by the judge.
- [Top-5 task mapping](top5_by_task.csv) maps every task to its `review_key` and ordered trajectory IDs.
- [Overall counts](defect_rates.csv) and [counts by family](defect_rates_by_family.csv) include all verdict categories and denominators.
- [Manifest](manifest.json) records the judge, [protocol](../../README.md), prompt digest, batch revisions and per-method counts. The archive contains 1,616 initial reviews, 3,152 continuation reviews, 12 Floor Plan replacements and 3 final retries. Each review appears once.
- [Checksums](SHA256SUMS) cover every other file in this directory. Run `sha256sum -c SHA256SUMS` here to check them. Each `result_sha256` hashes the nested `review` serialized with [the runner's encoder](../../lite_batch.py). Usage counts refer to the accepted reply.

All accepted inputs were checked against the [Qwen3-14B skills at cecc9b839](https://github.com/alex-jojo/bench/tree/cecc9b839ed978c3bffa17aa0116c6ff2aabf109/skills/14b%20skill). The [version record](../../../../skills/VERSION_NOTES.md) documents the Trace2Skill replacements. This snapshot uses the `success_evidence` outputs for FP01–FP12 and the updated W06 Top-5 skills. Superseded reviews are excluded.

SkillRefiner used `upstream_skillrefiner_cluster_format_v5` with `instance_rules_v2`. All 192 instances had complete intermediate format coverage. The format flag is independent of scoring coverage.

Before aggregation, the [Lite validator](../../lite.py) checked the accepted replies against the original inputs, including evidence IDs and exact quotes. These checks establish structural consistency. The judgments remain model assessments.
