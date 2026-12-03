# Baseline comparison

Compare ten conditions within each environment, instance and evaluation protocol. Use the same held-out questions, evaluator, model settings and scoring procedure for all ten. The [task catalog](../tasks/README.md) supplies the environment inputs. The [frozen skill index](../skills/README.md) identifies published collections and their verification records.

| Methods | Implementation | Artifact used at test time |
| --- | --- | --- |
| `direct`, `given_rules`, `direct20` | [Native suite inputs](../evaluation/baseline_suites.py) | The task alone, its explicit rules or its 20 public histories |
| `qwen_one` | [Pooled induction](../experiments/skill_experiments/pipeline.py) | One frozen skill per instance |
| `trace2skill` | [Trace2Skill adapter](../experiments/skill_experiments/trace2skill.py) | One instance-wide skill |
| `skillrefiner` | [Refinement worker](../experiments/skill_experiments/skillrefiner.py) and [v5 launcher](../experiments/skillrefiner_v5/README.md) | Selected v5 skill and its freeze receipt |
| `skillopt` | [Offline SkillOpt](skillopt_bench/README.md) | One frozen skill per instance |
| `qwen_merge20` | [Qwen merge](../experiments/skill_experiments/bool_downstream.py) | One merged skill per instance |
| `bge_top5` | [Top-five retrieval](../experiments/skill_experiments/bool_downstream.py) | Five selected leaves assembled for the current case |
| `skillpyramid` | [SkillPyramid](offline_skill_pyramid/README.md) | One skill created for the current case |

## Shared held-out evaluation

Run new baseline comparisons with `python -m skill_experiments eval FAMILY INSTANCE METHOD`.
This command accepts the ten baselines and the experimental `ease_replay` method in all four families. It uses the instance's native
questions, grading key and episode semantics. Set `OPENAI_COMPATIBLE_BASE_URL` to the API
root ending in `/v1`, or pass `--base-url`. Use a fresh output directory for each run.
The held-out solver uses temperature 0 for all methods and families, including every
turn of interactive evaluation. Skill generation uses its own sampling settings.

All four task families use one Qwen thinking chat completion per held-out turn.
Thinking and the final answer share the turn's output budget. The native grader
or tool environment receives the final answer and validates its format and content.
Metrics record `single-chat-thinking-v1` in `answer_protocol`. Each dispatched
turn has one `request.json`. Transport retries are recorded separately in
`automatic_retries` and included in `physical_api_requests`.

```sh
python -m skill_experiments eval multi_select PR01 direct --out runs/pr01/direct
python -m skill_experiments eval multi_select PR01 skillopt --skill-file learned/PR01/frozen/SKILL.md --out runs/pr01/skillopt
python -m skill_experiments eval state_prediction R01 bge_top5 --case-skills organized/R01/bge_top5/cases --out runs/rail/retrieve
python -m skill_experiments eval dependency R01 given_rules --out runs/ledger/rules
```

The family names are `boolean`, `multi_select`, `state_prediction` and `dependency`.
The instance-wide methods take `--skill-file`. SkillPyramid and retrieve-five take
`--case-skills` pointing to a directory of `<case>/TASK_SKILL.md` files; unavailable case
skills are reported separately from incorrect answers. For SkillRefiner, use the selected
v5 attempt's `SKILL.md` alongside its `FROZEN.json`. Submit new SkillRefiner jobs through
the [v5 launcher](../experiments/skillrefiner_v5/README.md). The evaluator records its refinement format
status separately from test coverage. Direct, given-rules and direct20 load their references
from the native suite. Floor Plan direct20 requires the office's published twenty public
training trajectories. If they are mounted separately, use `--histories TRAINING20.jsonl`.

For Grouped Ledger and Floor Plan, v5 training jobs can pass
`DependencyRefinementInputs("dependency", instance)` from `skill_experiments.family_inputs`
to SkillRefiner. The shared evaluator uses the same work-order seed and public histories to verify the frozen skill.

Multi-select defaults to interactive episodes with hidden step rewards. Select `--protocol selection`
explicitly for single-response comparisons. Use `--case` to evaluate one published case.
Each output includes `metrics.json`, the case IDs, sampling settings, skill digests,
per-case transcripts, and the native grades. Scores from before
`shared_baseline_evaluation_v1` retain their recorded protocol.

The SkillOpt evaluation wrapper and the supported `skill_experiments run` pipelines call the shared evaluator. Use the [historical checkout](../archives/standalone-evaluators/README.md) to reproduce standalone runs.

SkillOpt, SkillRefiner, Trace2Skill and SkillPyramid use the public rules of the selected environment and protocol at each generative stage. This includes conditional calls such as ranking excess SkillOpt edits, auditing a negative SkillRefiner proposal, repairing a Trace2Skill patch, and building a parent skill in SkillPyramid. The model retains its stage-specific response format. For a new comparison, generate the leaves with the current induction prompts and use a fresh output directory. Published frozen leaves and historical scores retain their original training conditions.

Use the public information in the same instance and protocol's single-trajectory Qwen input when writing, updating or merging skills. Boolean training supplies its four exact labels. Gift-box training supplies the item ID to name mapping from its training shelf. Interactive supplier review supplies the six check meanings. The selection protocol uses its own public review instructions. Meeting-room and letter training records supply switch and section evidence without an executor catalog. Offline construction and per-question skill creation follow the same catalog visibility. The executor still receives the complete current case. Intermediate evidence, minibatches, retrieval and output formats follow each method.

## Experimental EASE history replay

`ease_replay` learns one instance-wide skill in published training order. For each new
trajectory the model proposes up to three scoped explanations and complete revisions.
One shared verifier checks each revision against every trajectory seen so far. One
contradiction vetoes the revision. An unknown on an older trajectory is recorded and
adds no support. The new trajectory must directly support the proposed change.
Among eligible skills, the most directly supported trajectories win. Ties favor the
incumbent, then the proposer's ordering. If all revisions fail, the incumbent stays
available for revision. An incumbent with an outstanding contradiction cannot be frozen.

```sh
python -m skill_experiments.family_skills boolean MX01 extract --method ease_replay --config run-config.json --out runs/ease/MX01/skill
python -m skill_experiments eval boolean MX01 ease_replay --skill-file runs/ease/MX01/skill/SKILL.md --out runs/ease/MX01/eval
```

`rounds/` records every candidate, per-trajectory verdict, citation and selection.
The verifier judges the public observations and the code checks citation text and
decision coverage. Twenty trajectories require at most 20 proposal and 210 verification
calls. Each verification request contains one trajectory and the candidates being
compared. Test cases are scored with the final frozen skill.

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
| [SkillOpt offline](skillopt_bench/README.md) | Reflect on the fixed training trajectories and apply edits to the current skill. Evaluate the frozen skill on the held-out questions. |

## Organization of existing skills

For each instance, run `qwen_twenty` once. Each of the twenty Qwen induction prompts contains one trajectory and produces one skill. Freeze the twenty texts with their trajectory IDs. This extraction is a shared preparation step for the three scored conditions below.

| Condition | How the frozen collection is used |
| --- | --- |
| Qwen merge (`qwen_merge20`) | Give Qwen all twenty skill texts in one merge prompt. Use the same merged skill for every test question. |
| Retrieve five | Use the public test question to retrieve five of the twenty skill texts. Pass those five skills to the evaluator. |
| SkillPyramid | Use the twenty skills as the leaves of the offline pyramid. Build it once per instance and use it to create a task skill for each test question. |

The shared SkillPyramid runners rank nodes using public details of the current case, such as the email text, order profile, or starting state and requested action. The per-case `CREATION_INPUT.json` records the retrieval query. The `FRAMEWORK_CONSTRUCTION` and `DETAIL_INSTANTIATION` requests record the nodes supplied to the model.

The [Boolean runner](../tasks/boolean/suite/README.md#reuse-the-twenty-new-skills) prepares the three sets of test prompts from one seed directory with `downstream --method all`. Its retrieval method ID is `bge_top5`; the default encoder is Qwen. The twenty individual skills are training artifacts for the downstream methods.

### Run the shared-skill conditions in all four families

Use `python -m skill_experiments.family_skills FAMILY INSTANCE` for skill preparation. Existing `bool_skills INSTANCE` commands still select the Boolean family. Run the commands from the repository root. Select the family explicitly because both Grouped Ledger and Rail Junction use R01–R12.

| Family argument | Supported instances |
| --- | --- |
| `boolean` | MX01–MX12, OD01–OD12, CO01–CO12 and HT01–HT12 |
| `multi_select` | GB01–GB12, PR01–PR12, MR01–MR12, OL01–OL12 |
| `dependency` | W01–W12 (released workshop edition), R01–R12 (grouped ledger), CU01–CU12, and FP01–FP12 |
| `state_prediction` | P01–P12, TK01–TK12, Q01–Q12, R01–R12 (rail junction) |

The family skill commands use the interactive protocol for GB, PR, MR and OL. To reproduce the
single-response selection protocol, pass `--protocol selection` before the subcommand in every
step. Seed manifests identify the protocol. Use a fresh run directory when the public rules or
protocol change. Pooled induction, individual induction and merging read the public task rules
used by the corresponding executor. The merge takes the twenty frozen texts as evidence.
Top-five retrieval attaches its five texts to the same public opening.

For the four state prediction environments, the system message starts with the instance's public environment description and any board layout or button assignments. The family runner uses the same prefix for pooled induction, individual induction, merging, and all five test conditions. The user message carries the trajectories, source skills, or held-out question. Use `FamilyInputs.prediction_cases(given_rules=True)` for the explicit-rule test openings.

For example, check the public inputs for a gift-box instance, extract its twenty Qwen skills once, and prepare all three conditions. Replace both the family and the instance in the commands and output paths for another run. Use a fresh output directory for each extraction and downstream run.

```sh
python -m skill_experiments.family_skills multi_select GB01 check
python -m skill_experiments.family_skills multi_select GB01 direct20 --case Q01
python -m skill_experiments.family_skills multi_select GB01 extract --method qwen_twenty --config run-config.json --out runs/multi_select/GB01/seeds
python -m skill_experiments.family_skills multi_select GB01 downstream --method all --config run-config.json --seeds runs/multi_select/GB01/seeds --out runs/multi_select/GB01/organized
```

`check` exercises the twenty individual induction prompts and the twelve public test openings on CPU. `messages --method qwen_twenty --trace ID` prints a single induction prompt. Use an extraction endpoint configuration, local embedding weights and the pinned SkillPyramid checkout for the downstream run. The extraction manifest identifies the family and environment in `skill_schema`. The three method directories each contain the same twenty source hashes in `SOURCE.json` and twelve model-ready `cases/<case>/messages.json` files. For dependency tasks these messages start the interactive episode. Continue it with the environment's native tool and scoring loop.

Floor Plan reads `tasks/dependency/floor-plan/source/data/public/instances/<instance>/TRAINING20.jsonl` (one public trajectory per line). Tank reads `tasks/state_prediction/tank/source/data/<instance>/public/histories.json` (a JSON array). Each file must supply twenty distinct trajectory IDs for its own instance. Extraction reports a missing file or an incorrect count before contacting a model. Once the public data are in place, use the same commands for these instances.
