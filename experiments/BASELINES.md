# Baseline comparison

Compare ten conditions within each environment, instance and evaluation protocol. Use the same held-out questions, evaluator, model settings and scoring procedure for all ten. The inventory below specifies the planned comparisons. Runner support varies by environment.

## General baselines

| Condition | Evidence available at test time |
| --- | --- |
| Direct (`direct`) | The public task and current question. |
| Given rules (`given_rules`) | The public task, current question and explicit instance rules. |
| Direct 20 (`direct20`) | The public task, current question and all twenty public training trajectories. |

## Induction from trajectories

| Condition | How the skill is learned for each instance |
| --- | --- |
| Pooled Qwen (`qwen_one`) | Give Qwen all twenty original trajectories in one prompt. Reuse the resulting single skill for every test question. |
| Trace2Skill | Apply Trace2Skill to the original training trajectories. |
| SkillRefiner | Refine a skill using the original training trajectories and their recorded feedback. |
| SkillOpt offline | Apply SkillOpt's reflection and edit updates to the fixed training trajectories. Omit task re-execution and validation by solving tasks again during induction. Evaluate the frozen skill on the held-out questions. |

## Organization of existing skills

For each instance, run `qwen_twenty` once. Each of the twenty Qwen induction prompts contains one trajectory and produces one skill. Freeze the twenty texts with their trajectory IDs. This extraction is a shared preparation step for the three scored conditions below.

| Condition | How the frozen collection is used |
| --- | --- |
| Qwen merge (`qwen_merge20`) | Give Qwen all twenty skill texts in one merge prompt. Use the same merged skill for every test question. |
| Retrieve five | Use the public test question to retrieve five of the twenty skill texts. Pass those five skills to the evaluator. |
| SkillPyramid | Use the twenty skills as the leaves of the offline pyramid. Build it once per instance and use it to create a task skill for each test question. |

The [Boolean runner](../bool/README.md#reuse-the-twenty-new-skills) prepares the three sets of test prompts from one seed directory with `downstream --method all`. Its retrieval method ID is `bge_top5`; the default encoder is Qwen. The [four-family runners](README.md) also have a legacy `qwen_twenty` evaluation that attaches all twenty skills directly. Omit that extra score when reporting this ten-condition comparison. The offline SkillOpt adapter currently lives in the authoring workspace outside this repository.
