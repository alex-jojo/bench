# Qwen3-8B skill fidelity reviews

GPT-6.2 Sol reviewed **4,770 units across nine methods** with the [four-dimensional Lite prompt](../../ReviewPrompt_02_Final_Skill_Set_EN_v3_lite.txt) at high reasoning effort. The 19,080 verdicts concern the fidelity of the written skills to the reference rules. Held-out solver accuracy is a separate metric.

## Browse the judge's evidence

Choose a family, then open a method in an instance row. Each family has 48 instances.

[Boolean](index/boolean.md) · [Dependency](index/dependency.md) · [Multi-select](index/multi_select.md) · [State prediction](index/state_prediction.md)

For example, compare the [Trace2Skill FP01 review](reviews/trace2skill/dependency/FP01.json) with the [reviewed skill](https://github.com/alex-jojo/bench/blob/df1bfa0600736c25d07cc850fc681c8cd02bebfe/skills/8b%20skill/trace2skill/dependency/FP01/SKILL.md). In each JSON array, `review.dimensions` contains the four verdicts. Each item in `review.findings` gives the judge's `reason` and cites the supporting text by source ID. An omission may cite only the reference rule. The original examples and routing witnesses are included where supplied.

The 29,559 findings are the judge's stated explanations in the accepted final replies. Several findings can support one verdict. The 201 replies with empty findings retain all four verdicts. Lite supplies no additional rationale for those replies. The archive contains no private reasoning traces.

## Defect rates

Each cell reports the percentage and the count of `Found` verdicts among reviews with a definite decision on that dimension. The denominator is `Found` plus `Not found in this review`. It excludes `Insufficient evidence` and `Not applicable`. Each review counts at most once per dimension. A lower rate means the judge identified the defect less often. A negative verdict does not establish that the skill is correct.

### One review per instance

| Method | Reviews | Incomplete coverage | Incorrect claim | Overgeneralization | Unresolved conflict |
| --- | ---: | ---: | ---: | ---: | ---: |
| [SkillState L2](reviews/skillstate_l2/) | 192 | 47.92% (92/192) | 85.08% (154/181) | 73.40% (138/188) | 26.34% (49/186) |
| [SkillOpt v4](reviews/skillopt/) | 192 | 48.96% (94/192) | 94.18% (178/189) | 67.37% (128/190) | 27.51% (52/189) |
| [SkillRefiner v5](reviews/skillrefiner/) | 192 | 61.98% (119/192) | 93.65% (177/189) | 72.77% (139/191) | 16.32% (31/190) |
| [Trace2Skill](reviews/trace2skill/) | 192 | 56.54% (108/191) | 97.92% (188/192) | 71.20% (136/191) | 48.39% (90/186) |
| [Qwen One](reviews/qwen_one/) | 192 | 57.59% (110/191) | 94.57% (174/184) | 63.24% (117/185) | 10.75% (20/186) |
| [Qwen Merge20](reviews/qwen_merge20/) | 192 | 54.69% (105/192) | 94.62% (176/186) | 71.12% (133/187) | 24.19% (45/186) |
| [Qwen Twenty](reviews/qwen_twenty/) | 192 | 67.02% (128/191) | 100.00% (192/192) | 97.35% (184/189) | 96.35% (185/192) |

### Task-specific reviews

| Method | Reviews | Incomplete coverage | Incorrect claim | Overgeneralization | Unresolved conflict |
| --- | ---: | ---: | ---: | ---: | ---: |
| [SkillPyramid](reviews/skillpyramid/) | 2,304 | 51.18% (521/1,018) | 89.34% (1,920/2,149) | 46.91% (1,040/2,217) | 8.98% (203/2,260) |
| [BGE Top-5](reviews/bge_top5/) | 1,122 | 57.20% (290/507) | 98.65% (1,096/1,111) | 80.09% (869/1,085) | 70.31% (765/1,088) |

SkillPyramid has one review per task. For BGE Top-5 the judge saw all five skills together in the supplied order. Tasks with the same ordered set in the same instance share one review. The 2,304 task rows map to 1,122 distinct reviews, each counted once. Coverage may depend on task facts unavailable to the judge. For example, SkillPyramid has 1,286 inconclusive coverage verdicts out of 2,304. Compare denominators alongside rates.

## Files and provenance

- [Unit scores](unit_scores.csv) lists all verdicts, finding counts, source paths, hashes and review files. Match `key` to an array entry in `review_file`. The outer `case_id` identifies the task when applicable. The nested `review.case_id` is the blinded identifier used by the judge.
- [Top-5 task mapping](top5_by_task.csv) maps every task to its `review_key` and ordered trajectory IDs.
- [Overall counts](defect_rates.csv) and [counts by family](defect_rates_by_family.csv) include all verdict categories and denominators.
- [Manifest](manifest.json) records the judge, [protocol](../../README.md), prompt digest, batch revisions and per-method counts. The 3,306 retained reviews, 1,452 continuation reviews and 12 replacement reviews are disjoint.
- [Checksums](SHA256SUMS) cover every other file in this directory. Run `sha256sum -c SHA256SUMS` here to check them. Each `result_sha256` hashes the nested `review` serialized with [the runner's encoder](../../lite_batch.py). Usage counts refer to the accepted reply.

All accepted inputs were checked against the [Qwen3-8B skills at df1bfa060](https://github.com/alex-jojo/bench/tree/df1bfa0600736c25d07cc850fc681c8cd02bebfe/skills/8b%20skill). The [version record](../../../../skills/VERSION_NOTES.md) documents the regenerated FP08 R14 and the Trace2Skill replacements. This snapshot uses the revised FP08 sources and the `success_evidence` Trace2Skill outputs for FP01–FP12. Superseded reviews are excluded.

SkillRefiner used `upstream_skillrefiner_cluster_format_v5` with `instance_rules_v2`. The intermediate format status is `partial` for Multi-select PR05 and State prediction R08 and TK09. All three had valid final skills and completed reviews. The format flag is independent of scoring coverage.

Before aggregation, the [Lite validator](../../lite.py) checked the accepted replies against the original inputs, including evidence IDs and exact quotes. These checks establish structural consistency. The judgments remain model assessments.
