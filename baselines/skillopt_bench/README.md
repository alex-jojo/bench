# Offline SkillOpt

Each instance starts with an empty skill. The optimizer reads the twenty public training histories and their recorded outcomes. It proposes edits, merges the proposals and ranks the edits before applying them. The benchmark then freezes the resulting Markdown and scores it on twelve held-out questions with the environment's native prompts and grader.

| CLI environment | Published suite | Example instance |
| --- | --- | --- |
| `mail` | Balanced Boolean mail priority | MX01 |
| `order` | Balanced Boolean checkout promotions | OD01 |
| `routing` | Balanced Boolean code review routing | CO01 |
| `hotel` | Balanced Boolean hotel booking | HT01 |
| `gb` | Interactive gift-box packing | GB01 |
| `pr` | Interactive supplier review, native short IDs | PR01 |
| `mr` | Interactive meeting rooms | MR01 |
| `ol` | Interactive onboarding letters | OL01 |
| `puzzle` | Puzzle state prediction, short v5 | P01 |
| `tank` | Tank state prediction | TK01 |
| `queue_editor` | Queue Editor state prediction | Q01 |
| `rail_junction` | Rail Junction state prediction | R01 |
| `workflow` | Released twelve-instance workshop suite | W12 |
| `grouped_ledger` | Grouped Ledger work orders | R01 |
| `component_upgrade` | Component Upgrade installation orders | CU01 |
| `floor_plan` | Floor Plan work orders | FP01 |

## Run one instance

Run these commands at the repository root with an OpenAI-compatible model endpoint. Set `OPENAI_COMPATIBLE_API_KEY` if the endpoint requires authentication. The requirements pin the upstream SkillOpt revision used by this adapter.

```sh
python -m pip install -r baselines/skillopt_bench/requirements.txt
python -X utf8 -m skillopt_bench.run prepare mail --instance MX01
python -X utf8 -m skillopt_bench.run train mail --instance MX01 --base-url http://localhost:8000/v1
python -m skill_experiments eval boolean MX01 skillopt \
  --skill-file outputs/skillopt_offline/mail/MX01/frozen/SKILL.md \
  --base-url http://localhost:8000/v1 --out runs/mail/MX01/skillopt
```

Omit `--instance` to prepare or train all twelve instances of the selected environment. Use the published checkout data for the interactive GB, MR and OL suites, Tank, Queue Editor, Rail Junction, Grouped Ledger, Component Upgrade and Floor Plan. The environment name distinguishes the two suites with IDs R01–R12.

Single-round training writes to `outputs/skillopt_offline/<environment>/<instance>/`. The six default reflection batches group successes and failures separately and all read the same initial draft. For sequential updates, pass `--rounds 5` to `train` and select the skill under `outputs/skillopt_sequential/` for evaluation. Each round reads a disjoint subset of histories and the previous round's skill. Use `--out` to compare separate configurations.

Held-out evaluation uses the [shared baseline evaluator](../README.md#shared-held-out-evaluation).
Each held-out turn uses one thinking-enabled chat completion. The evaluator sends
the final answer or action to the native grader. Use a fresh evaluation directory
when switching from an earlier protocol.

## Edit and retry behavior

The [instance prompts](instance_prompts.py) ask both analysts to infer concrete conditions and effects for the current instance. One observation can establish a transition or rule out an option. The analysts put that evidence in `patch.reasoning` and the rule in the skill edit. The two group merges and the final merge preserve exceptions and resolve conflicting claims using the reported evidence. When edits exceed the budget, ranking favors missing decisions, dependencies and transitions. The prompts are shared across all environments.

The training receipt identifies this version as `instance_rules_v4`. Use a fresh output directory when switching prompt versions.

Only the current skill is editable. With an empty draft, analysts can append Markdown rules or return an empty edits array. With a populated draft, insertions, replacements and deletions must quote an existing anchor. The merger checks the same rules. If a merge reply is unusable, upstream SkillOpt falls back to the validated input edits.

Each reflection batch records its training IDs, request and final response or error in `reflection_attempts/`. Incomplete or invalid replies are retried up to three attempts per invocation. Rerun the same training command after an unresolved batch to reuse its completed siblings and earlier rounds. A completed run publishes `frozen/SKILL.md` and its SHA-256. Only the separate `eval` command runs the held-out cases.

Run the integration tests with `python -X utf8 -m unittest skillopt_bench.test_integration -v`. They use the pinned optimizer and published datasets, with simulated HTTP responses for model inference.
