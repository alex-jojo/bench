# Baseline comparison

Compare ten conditions within each environment, instance and evaluation protocol. Use the same held-out questions, evaluator, model settings and scoring procedure for all ten. The inventory below specifies the planned comparisons. Runner support varies by environment.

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
| [SkillOpt offline](../skillopt_bench/README.md) | Reflect on the fixed training trajectories and apply edits to the current skill. Evaluate the frozen skill on the held-out questions. |

## Organization of existing skills

For each instance, run `qwen_twenty` once. Each of the twenty Qwen induction prompts contains one trajectory and produces one skill. Freeze the twenty texts with their trajectory IDs. This extraction is a shared preparation step for the three scored conditions below.

| Condition | How the frozen collection is used |
| --- | --- |
| Qwen merge (`qwen_merge20`) | Give Qwen all twenty skill texts in one merge prompt. Use the same merged skill for every test question. |
| Retrieve five | Use the public test question to retrieve five of the twenty skill texts. Pass those five skills to the evaluator. |
| SkillPyramid | Use the twenty skills as the leaves of the offline pyramid. Build it once per instance and use it to create a task skill for each test question. |

The shared SkillPyramid runners rank nodes using public details of the current case, such as the email text, order profile, or starting state and requested action. The per-case `CREATION_INPUT.json` records the retrieval query. The `FRAMEWORK_CONSTRUCTION` and `DETAIL_INSTANTIATION` requests record the nodes supplied to the model.

The [Boolean runner](../bool/README.md#reuse-the-twenty-new-skills) prepares the three sets of test prompts from one seed directory with `downstream --method all`. Its retrieval method ID is `bge_top5`; the default encoder is Qwen. The [four-family runners](README.md) also have a legacy `qwen_twenty` evaluation that attaches all twenty skills directly. Omit that extra score when reporting this ten-condition comparison.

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

Floor Plan reads `floor_plan_env/data/public/instances/<instance>/TRAINING20.jsonl` (one public trajectory per line). Tank reads `tank_env/data/<instance>/public/histories.json` (a JSON array). Each file must supply twenty distinct trajectory IDs for its own instance. Extraction reports a missing file or an incorrect count before contacting a model. Once the public data are in place, use the same commands for these instances.
