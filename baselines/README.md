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
This command accepts all ten methods in all four families. It uses the instance's native
questions, grading key and episode semantics. Set `OPENAI_COMPATIBLE_BASE_URL` to the API
root ending in `/v1`, or pass `--base-url`. Use a fresh output directory for each run.
The held-out solver uses temperature 0 for all methods and families, including every
turn of interactive evaluation. The standalone `python -m multi_select interactive`
command uses the same default. Skill generation uses its own sampling settings.

The four Boolean, four state-prediction and four multi-select environments use
two vLLM completions per held-out turn. The first produces reasoning. The second
continues from those tokens and emits one JSON answer or tool call. Both share
the original turn budget and use the same temperature and seed. Only the second
response reaches the native environment or grader. GB constrains the final call
to its public action list. The other environments constrain JSON object syntax.
Point the evaluator at a vLLM completions endpoint and supply its matching local
Qwen tokenizer with `--tokenizer` if absent from `storage/models/Qwen3-4B`.
Metrics identify the decoder in `answer_protocol`. `test_model_calls` counts
environment turns and `recorded_test_requests` counts the individual requests.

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

Multi-select defaults to interactive episodes with hidden step rewards. The interactive
executor requires the matching local tokenizer (override with `--tokenizer`) and the vLLM
completions endpoint for its native action decoding. Select `--protocol selection`
explicitly for single-response comparisons. Use `--case` to evaluate one published case.
Each output includes `metrics.json`, the case IDs, sampling settings, skill digests,
per-case transcripts, and the native grades. Scores from before
`shared_baseline_evaluation_v1` retain their recorded protocol.

The SkillOpt `eval` command uses this evaluator automatically. The shared pipeline's
`run` command uses it for the published balanced mail, PR, puzzle and workflow suites;
`--legacy-evaluation` replays the pipeline's earlier protocol. Environment-specific
historical scripts are available for reproducing their original experiments.

SkillOpt, SkillRefiner, Trace2Skill and SkillPyramid use the public rules of the selected environment and protocol at each generative stage. This includes conditional calls such as ranking excess SkillOpt edits, auditing a negative SkillRefiner proposal, repairing a Trace2Skill patch, and building a parent skill in SkillPyramid. The model retains its stage-specific response format. For a new comparison, generate the leaves with the current induction prompts and use a fresh output directory. Published frozen leaves and historical scores retain their original training conditions.

Use the public information in the same instance and protocol's single-trajectory Qwen input when writing, updating or merging skills. Boolean training supplies its four exact labels. Gift-box training supplies the item ID to name mapping from its training shelf. Interactive supplier review supplies the six check meanings. The selection protocol uses its own public review instructions. Meeting-room and letter training records supply switch and section evidence without an executor catalog. Offline construction and per-question skill creation follow the same catalog visibility. The executor still receives the complete current case. Intermediate evidence, minibatches, retrieval and output formats follow each method.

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

The [Boolean runner](../tasks/boolean/suite/README.md#reuse-the-twenty-new-skills) prepares the three sets of test prompts from one seed directory with `downstream --method all`. Its retrieval method ID is `bge_top5`; the default encoder is Qwen. The [four-family runners](../experiments/README.md) also have a legacy `qwen_twenty` evaluation that attaches all twenty skills directly. Omit that extra score when reporting this ten-condition comparison.

### Run the shared-skill conditions in the other three families

Run the commands from the repository root. Select the family explicitly because both Grouped Ledger and Rail Junction use R01–R12.

| Family argument | Supported instances |
| --- | --- |
| `multi_select` | GB01–GB12, PR01–PR12, MR01–MR12, OL01–OL12 |
| `dependency` | W01–W12 (released workshop edition), R01–R12 (grouped ledger), CU01–CU12, FP01–FP12, and the CU01S export-only variant |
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
