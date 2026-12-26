# 8b skill

Qwen3-8B generated these skills for 192 instances in 16 benchmark environments.
Files are grouped by method, family and instance.

[SkillState](skillstate/README.md) covers all 192 instances with L1 drafts, Predict Cross selections and [frozen L2 skills](skillstate/L2/README.md). The [SkillState checksums](skillstate/SHA256SUMS) cover these files separately from the methods below.

The original snapshot dates to December 3, 2026. On December 17, 2026 (UTC+8), Qwen3-8B regenerated all 192 [qwen_one](qwen_one/) skills at benchmark revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd). Each skill comes from a single prompt containing 20 public training trajectories for that instance.

On December 17, 2026 (UTC+8), Qwen3-8B completed all 192 [qwen_twenty](qwen_twenty/) instance sets at revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd). Each set contains 20 individual trajectory skills and their ordered concatenation, for a total of 3,840 individual skills. For W02, the model regenerated R15 and reused the other 19 skills.

On December 17 and 18, 2026 (UTC+8), Qwen3-8B generated all 192 [qwen_merge20](qwen_merge20/) summaries at benchmark revision [`15b55c9e`](https://github.com/alex-jojo/bench/commit/15b55c9edbf0e10faed77740b5571d81acc9fbb4). Each summary uses the 20 individual skills in the corresponding [qwen_twenty](qwen_twenty/) set.

The December 17 and 18 [SkillPyramid](skillpyramid/) runs used those same sets at benchmark revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd). The collection contains 192 frozen trees and 2,304 task skills, one for each public case opening. The last eight instances used an updated parser to complete missing outputs.

On December 17 and 18, 2026 (UTC+8), Qwen3-8B regenerated all 192 [SkillOpt](skillopt/) skills in two batches of 8 and 184 instances. Each skill uses 20 public training trajectories from its own instance and the [instance_rules_v4 prompts](https://github.com/alex-jojo/bench/blob/80305b8bfd66e09b5534accbac29e93cc3f751d2/baselines/skillopt_bench/instance_prompts.py).

On December 18, 2026 (UTC+8), Qwen3-8B generated all 192 [Trace2Skill](trace2skill/) skills using 20 public training trajectories per instance. The first run completed 183 instances, and a retry completed the remaining nine. Each file preserves the frozen input to the evaluator, including any reference files serialized by the [Trace2Skill adapter](../../tasks/boolean/email-priority/source/mail_trace2skill_upstream.py).

On December 17 and 18, 2026 (UTC+8), Qwen3-8B generated all 192 [SkillRefiner](skillrefiner/) skills using 20 training trajectories per instance. The v5 runs retained 12 skills from `instance_rules_v1` and produced 180 using `instance_rules_v2`. The [coverage file](coverage.json) lists the source batch and prompt version for each instance. All final merges passed validation. PR05 and R08 each had one rejected proposal, and TK09 had one rejected audit response. Their format receipts record `partial`. These counts describe generation only.

## Floor Plan process feedback

The December 25–26 runs at [revision 8803b996](https://github.com/alex-jojo/bench/commit/8803b996ef1ccb6483bc7e949f5bfcacdbc79142) cover all 108 combinations of nine methods and 12 Floor Plan instances (FP01–FP12), including 12 [SkillState](skillstate/L2/coverage.json) libraries. Each instance has 20 public training trajectories with step rewards and cumulative progress. The [coverage record](coverage.json) identifies the source run for each of the other eight methods. These records cover generation only.

For FP01, FP02, FP05, FP06 and FP09, SkillRefiner reused the verified summaries, proposals and audits. Only the final merge used JSON Schema decoding. The prompt and sampling settings stayed the same.

For FP08, the frozen [Qwen Twenty set](qwen_twenty/dependency/FP08/SKILL.md) retains the original R14 output, including a mixed-language phrase. Merge20 and SkillPyramid used a [regenerated R14 skill](retry_inputs/qwen_twenty/dependency/FP08/individual_skills/R14.md) and the other 19 original skills. The [combined retry input](retry_inputs/qwen_twenty/dependency/FP08/SKILL.md) preserves that exact set.

| Method | What it contains | Complete groups | Partial groups | Unavailable groups |
| --- | --- | ---: | ---: | ---: |
| [qwen_one](qwen_one/) | One instance skill induced from twenty pooled training trajectories. | 192 | 0 | 0 |
| [qwen_twenty](qwen_twenty/) | One skill per training trajectory, plus the ordered concatenation when frozen. | 192 | 0 | 0 |
| [qwen_merge20](qwen_merge20/) | One model-written summary of the twenty trajectory skills. | 192 | 0 | 0 |
| [trace2skill](trace2skill/) | The final skill directory as serialized by the Trace2Skill adapter. | 192 | 0 | 0 |
| [skillrefiner](skillrefiner/) | The frozen SkillRefiner v5 proposal and its format receipt. | 192 | 0 | 0 |
| [skillopt](skillopt/) | The frozen offline SkillOpt skill, with the replay selection gate disabled. | 192 | 0 | 0 |
| [skillpyramid](skillpyramid/) | One frozen tree and 12 task skills generated from public case openings. | 192 | 0 | 0 |
| [bge_top5](bge_top5/) | Five retrieved trajectory skills for each of 12 cases per instance. | 192 | 0 | 0 |

For [Top-5 retrieval](bge_top5/), Qwen3-Embedding-0.6B ranked the 20 Qwen3-8B trajectory skills for each case. Each of the 2,304 `cases/<case>/TASK_SKILL.md` files contains the five selected texts in trajectory ID order. The files match the inputs used for evaluation.

A complete group contains the expected set of generated artifacts. Partial groups contain the available finished files. Coverage reflects generation only. Model-authored text can contain incorrect rules.

The family directories are `boolean`, `multi_select`, `dependency` and `state_prediction`. Instance IDs such as `R01` are local to their family.

For SkillPyramid, `pyramid/` contains the frozen instance tree. `cases/<case>/TASK_SKILL.md` contains the skill generated using that case's public opening. For the twenty-trajectory method, `individual_skills/` holds the individual texts and `SKILL.md` holds their frozen concatenation when available.

[Coverage and source runs](coverage.json) record every planned group, including missing outputs, and the SkillRefiner format status separately from scoring. [SHA-256 checksums](SHA256SUMS) cover this index, the coverage record, the eight methods in the table and the retry inputs and collections.

## Trace2Skill with success evidence

The December 25 retry used the success-evidence prompt at revision `8d84c58e4` for [CU02](trace2skill_success_evidence/dependency/CU02/SKILL.md), [GB12](trace2skill_success_evidence/multi_select/GB12/SKILL.md) and [OL11](trace2skill_success_evidence/multi_select/OL11/SKILL.md). The [retry record](trace2skill_success_evidence/coverage.json) includes the prompt and skill checksums for each instance. The [original Trace2Skill collection](trace2skill/) remains available separately.

## SkillRefiner v5 with `instance_rules_v2`

On December 26, Qwen3-8B regenerated the final merges for 12 instances using the verified summaries, proposals and audits. Ten merges passed in the first batch. Separate retries completed MX01 and R01. The [generation record](skillrefiner_v5_instance_rules_v2/coverage.json) lists the source run, checksum and format receipt for each instance.

| Family | Frozen skills |
| --- | --- |
| Boolean | [MX01](skillrefiner_v5_instance_rules_v2/boolean/MX01/SKILL.md) |
| Dependency | [CU08](skillrefiner_v5_instance_rules_v2/dependency/CU08/SKILL.md), [CU12](skillrefiner_v5_instance_rules_v2/dependency/CU12/SKILL.md), [FP01](skillrefiner_v5_instance_rules_v2/dependency/FP01/SKILL.md), [R01](skillrefiner_v5_instance_rules_v2/dependency/R01/SKILL.md), [R06](skillrefiner_v5_instance_rules_v2/dependency/R06/SKILL.md) |
| Multi-select | [PR02](skillrefiner_v5_instance_rules_v2/multi_select/PR02/SKILL.md), [PR03](skillrefiner_v5_instance_rules_v2/multi_select/PR03/SKILL.md), [PR05](skillrefiner_v5_instance_rules_v2/multi_select/PR05/SKILL.md), [PR07](skillrefiner_v5_instance_rules_v2/multi_select/PR07/SKILL.md), [PR11](skillrefiner_v5_instance_rules_v2/multi_select/PR11/SKILL.md), [PR12](skillrefiner_v5_instance_rules_v2/multi_select/PR12/SKILL.md) |

All 12 final merges passed validation. [PR05](skillrefiner_v5_instance_rules_v2/multi_select/PR05/FROZEN.json) retains the format status `partial` because the earlier audit trail includes one rejected proposal. This status describes generation only.

The [original collection](skillrefiner/) remains available separately. The [FP01 retry](skillrefiner_v5_instance_rules_v2/dependency/FP01/SKILL.md) uses the earlier training histories. The [Floor Plan version with step rewards](skillrefiner/dependency/FP01/SKILL.md) uses the updated histories.
