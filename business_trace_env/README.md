# Business lookup (BR01)

The standard benchmark uses `data/br01_dependency_v5`. Across four warehouse/staff overlap conditions it records twenty scripted environment replays (15 complete successes, four wrong submissions and one budget exhaustion) and twelve held-out workflows. Pass `--data` explicitly to select v5. The standalone CLI defaults to v4 for compatibility. The manifest selects tools and scoring.

```bash
python -m business_trace_env.serve --data data/br01_dependency_v5 --training --case TR11 --feedback
python -m business_trace_env.serve --data data/br01_dependency_v5 --case WF04
python -m business_trace_env.audit_dependency_dataset --data data/br01_dependency_v5 --out results/fresh-report.json
```

For induction use one of `public/training/LEARNER_PACK.json`, the full JSONL or the Markdown view. The compact pack factors out shared protocol and task text and reconstructs the records field by field. Supply only the training export to the learner. `TEST_PUBLIC.zip` contains test inputs and `AUTHOR_FULL.zip` includes answers.

WF01–WF12 vary the starting evidence and available tools while paired cases share their backend facts. A case can start from scratch, continue a verified prefix, include unrelated real records or remove optional tools. The initial valid achievements form M0. Only new achievements earn reward, and complete coverage counts all seven including M0. The shortest call counts are 7, 6, 5, 4, 3, 2, 4, 3, 4, 3, 3 and 2. Repeated lookups add cost.

`dependency_identification.py` freezes the workflow from public training alone. `private/IDENTIFIABILITY.json` gives candidates and counterexamples. `private/EVIDENCE_CERTIFICATE.json` records independent execution on all twelve tests. Under the specified source truth tables, optional X/W tools and additional AND prerequisites, one behavioral equivalence class survives. Public state, SKU, role and date filters isolate workflow composition.

```bash
python -m business_trace_env.check_dependency_dataset_adapter --data data/br01_dependency_v5 --out results/fresh-check
```

The earlier snapshot also supports interface compatibility checks.

```bash
python -m business_trace_env.serve --data data/br01_v4 --profile dependency --training --case T1 --feedback
python -m business_trace_env.serve --data data/br01_v4 --profile dependency --case Q01
```

In v5 obtain a `line_id` from a real observation before calling `list_line_shipments(line_id=..., purpose="fulfilment", valid_only=true)`. The line determines its order. `get_shipment` accepts an already observed shipment ID. Historical v4 trajectories retain their original contract.

`seven_equal_target_achievements_v1` awards one point each for acquiring the customer, order, line, fulfillment, shift, email and correct submission (A–G). A candidate set containing the target earns acquisition credit. Later arguments and the final answer test selection. Duplicate, failed and unrelated queries earn zero. When records coincide, an early lookup can earn legitimate credit.

The executor checks observed references and budgets. Independent actions may occur in either order and a static manager lookup can be redundant. Test feedback hides scores.

New manifests specify `tool_contract` (here `br01_line_fulfilment_v1`) and `progress_scheme`. `--profile dependency` overrides the current session only. The batch, single-case, audit and reference runners support it. `demo --trajectory` replays the recorded contract.

Check the executor on an existing world without producing training trajectories:

```bash
python -m business_trace_env.check_dependency --data data/br01_v4 --out results/fresh-check.json
python -m business_trace_env.check_qwen_adapter --data data/br01_v4 --profile dependency --out results/fresh-check
```

## Earlier v4 workflow

The following entry points cover the v4 default and related historical datasets. V4 enforces prerequisite milestones in its process score.

| Files | Purpose |
| --- | --- |
| `serve.py`, `demo.py` | Tool interface and author replays |
| `run_qwen.py`, `run_test12.py` | Single-case and batch evaluation |
| `watch_progress.py`, `watch_test12.py` | Progress monitors |
| `core.py`, `catalog.py`, `scoring.py` | Queries, schemas and grading |
| `build_fixture.py`, `build_contrast_fixture.py`, `build_workflow_fixture.py` | Rebuild v1–v4 fixtures |
| `audit.py`, `audit_workflow.py`, `audit_qwen.py` | Data and model-run audits |
| `check_action_parser.py`, `check_qwen_adapter.py` | Offline protocol tests |
| `reference.py`, `policies/` | Author reference and given rules |

`build_fixture.py` is shared by builders and auditors. Historical maintenance helpers are retained in the server archive.

Run `python -m business_trace_env.run_test12 --out results/fresh_run` for the Q01–Q12 given-rules baseline. Each case has independent context and 14 steps. `--preflight-only` checks the twelve initial inputs. Monitor with `python -m business_trace_env.watch_test12 --run results/fresh_run`. Parse errors retain their locations and are recorded on the first attempt.

Add `--no-rules` for the direct `no_skill` condition. It uses the generic action protocol, public tool schemas and current task. Its manifest records `given_rules_provided=false` and `rules_sha256=null`. The auditor reconstructs each initial request for the selected condition.

V4 uses three training tasks (T1–T3) and twelve v3 held-out questions, worlds and answers. The public task gives the customer, region, SKU and timestamp. Use `--data data/br01_v3` for the older ordering/warehouse conflict and eleven-step grading. V1 and v2 select their respective grading through their manifests.

## Action parser

`optional_thought_trailing_braces_v1` reads one JSON object from the beginning of the output, with an `action` containing `name` and `arguments`, and an optional string `thought`. It tolerates extra closing braces and whitespace after a complete object. It rejects ambiguous or incomplete JSON, duplicate keys, NaN and Infinity.

Argument types, tool names and ID visibility are checked by the environment. Each accepted action uses one call.

Per-step `decision_parse.json` records the original final-text SHA-256, parsed action, optional thought status, ignored suffix and extra-brace count. The next context retains the model's original text. Summaries separate rejections from tolerant acceptance. Omitted-thought and trailing-brace counts can overlap.

The manifest and batch configuration pin `action_parser_version`. Historical records without the field use `strict_thought_v1`. The historical v1 given-rules scores were 5/12 under the strict protocol and 12/12 under the tolerant protocol. V4 was checked offline.

Run the parser and adapter checks:

```bash
python -m business_trace_env.check_action_parser --history results/br01_given_rules_thinking_test12_20261103_v1 --out results/fresh-check
python -m business_trace_env.check_qwen_adapter --data data/br01_v4 --out results/fresh-adapter-check
```

The parser check re-reads recorded responses. The other check exercises the environment through an offline stub.

## Model execution

Add `--given-rules business_trace_env/policies/br01_given_process_v1.md` to a single-case run to freeze the policy text and its hash. The default is `no_skill`. `python -m business_trace_env.watch_progress --run results/fresh_run` reads progress.

`run_qwen` sends one decision at a time to Qwen3-4B, executes the model's query and returns the observation. The author reference, historical examples and skill are supplied only by conditions that request them.

The following dry run checks service health and tokenizes fixed inputs:

```sh
python -m business_trace_env.run_qwen --training --dry-run --out results/br01_qwen_preflight_NEW
```

For inference, omit `--dry-run` and choose a fresh output directory. Defaults include thinking, temperature 0.6, top-p 0.95 and 4,096 output tokens. Training uses 32 calls, test uses 14. `--feedback` exposes training process rewards. Uncertain requests are recorded without a retry.

Each step saves `request.json`, `raw_response.json`, separated reasoning and final answer, the event and returned observation. `TRACE.md` holds the trajectory. Later context excludes previous native reasoning. Missing final actions and context exhaustion end execution.

Historical model runs, preflight results and stub tests are recorded separately.

The environment uses the Python standard library for read-only queries. The design draws on the entity organization of SkillLearnBench and the small API, reset and trace interfaces of SkillEvolBench.

## Author demonstration

Run from the repository root:

```sh
python -m business_trace_env.demo --training --noise
```

The example shows a successful nine-call workflow with a redundant branch. Other demos show broad candidate lists, wrong submissions, genuine budget exhaustion and a held-out case.

```bash
python -m business_trace_env.demo --training --broad
python -m business_trace_env.demo --trajectory T2-R05
python -m business_trace_env.demo --trajectory T2-R08
python -m business_trace_env.demo --case Q05
```

`demo` displays backend scores for scripted policies and recorded actions. Use `serve` for the public test interface.

## Task and dependencies

Given a customer, region, SKU and timestamp, find the most recent completed order by order time. Follow the target line to its valid original fulfillment warehouse. Retrieve the outbound duty contact effective at the requested time. Submit `order_id`, `warehouse_id`, `person_id` and `email`.

```mermaid
flowchart LR
 A[Customer] --> B[Order]
 B --> C[Line and SKU]
 C --> D[Fulfillment warehouse]
 D --> E[Active shift]
 E --> F[Email]
 F --> G[Submission]
 D -.-> X[Static manager]
```

Default warehouses, static managers, other SKUs, role assignments and future shifts are valid database records. A wrong chain can produce valid observations.

## Seven equal v4 milestones

A–G cover customer, order, line, shipment, shift, email and correct submission. Each call earns at most one point. Progress is the total divided by seven.

A–F require the preceding target milestones. Early, repeated and unrelated queries earn zero, with no retrospective credit. A required candidate lookup earns its point if it includes the target. Correct submission can earn G even with missing prerequisites.

In T1 the default-warehouse shortcut A→B→E→F→G can yield the correct answer but earns 3/7 (A, B, G). The static-manager shortcut can earn 5/7 (A, B, C, D, G). A full seven-call reference earns 7/7 through exact or broad candidate lookups.

An author-labeled distraction X must earn zero and be removable without changing complete success.

V4 batch grading uses `exact_answer_and_all_milestones_v1`: four correct fields and 7/7. `trace_success`, batch `correct` and `accuracy` measure complete success. `answer_correct` and `answer_accuracy` report final answers separately. In training these correspond to `workflow_success` and `task_success`. V1–v3 retain their eleven-item schemes.

## JSONL interface

```bash
python -m business_trace_env.serve --training --case T2 --feedback
python -m business_trace_env.serve --case Q01
```

The first line contains the task, tool schema and budget. Send one JSON call per line, using the customer name and region from the current task.

```json
{"tool":"search_customers","arguments":{"name":"<customer from task>","region":"<region from task>"}}
```

Use IDs from the question or prior observations. Only read-only queries and a final submission are available. Test mode rejects `--feedback` and hides reward, progress, success and private checkpoints.

Submission ends the episode. Invalid calls also use budget. Training allows 32 calls and test allows 14.

## Files and visibility

V4 fixtures are under `data/br01_v4/`.

| Path | Contents |
| --- | --- |
| `public/tools.json` | Tool arguments and semantics |
| `public/training/tasks.json` | T1–T3 tasks keyed by `task_id` |
| `public/training/trajectories.jsonl` | Twenty recorded scripted attempts with feedback |
| `public/test/questions.jsonl` | Twelve held-out questions |
| `private/worlds.json`, `private/answers.json` | Backend snapshots and answers |
| `private/annotations.json`, `private/seed.json` | Milestone diagnostics and provenance |
| `private/OFFLINE_AUDIT.json`, `private/WORKFLOW_CONTRAST.json` | Audit and candidate comparison |
| `PREVIEW.md` | Author preview |

The extractor receives public training and tool definitions. Skill-only execution receives the frozen skill, current task and tools. Keep answers, author previews and reference programs on the backend.

Serve only the selected messages to the model. A checkout containing private files is an author workspace.

## V4 verification

Each training task has its own frozen snapshot. All attempts within the task share its facts.

| Task | Attempts | Default = actual warehouse | Manager = duty contact | Successful answer paths |
| --- | ---: | --- | --- | --- |
| T1 | 4 | Yes | Yes | Default, fulfillment, manager |
| T2 | 8 | No | Yes | Fulfillment, manager |
| T3 | 8 | Yes | No | Default, fulfillment |

Twelve of the twenty scripted attempts return the correct answer, eight of them with full coverage. Six submit wrong answers and two exhaust 32 calls. All three candidate workflows obtain their order IDs from the customer and order searches.

Across the three tasks, 3, 2 and 2 candidates survive the final-answer test. Only the fulfillment/shift path survives all three. Within an individual task, process rewards also expose missed milestones. The shortest full reference uses seven calls.

Q01–Q12 vary the customers, IDs, dates, order states, sort order, SKUs, warehouses, roles and effective periods. All belong to BR01.

```bash
python -m business_trace_env.audit
```

Rebuild from v3 with `python -m business_trace_env.build_workflow_fixture --source data/br01_v3 --out results/fresh_v4`. Check the dataset with `python -m business_trace_env.audit_workflow --data data/br01_v4 --source data/br01_v3`.

V4 checks replay each trajectory, test per-call rewards, duplicate and early queries, branch removal and 84 milestone deletions, independently compute SQL answers, run 24 exact/broad reference paths and check ordering, feedback isolation and exhaustion.

These are deterministic program checks. The twenty examples distinguish the declared candidates.
