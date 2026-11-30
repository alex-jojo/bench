# Report preparation

**R01** · [Training histories](../../../report_refresh_env/data/grouped_training_v10/public/instances/R01/TRAINING20.jsonl) · [Held-out cases](../../../report_refresh_env/data/grouped/evaluation/WORK_ORDERS.json) · [Protocol](../../../report_refresh_env/protocol.py) · [Grader](../../../report_refresh_env/grouped.py) · [Native package](../../../report_refresh_env/)

Work orders are grouped by instance pair. Select the pair containing the requested ledger ID.

See the [runner-native training logs and test verification](../../../dependency_trajectories/README.md) for the scripted CPU trajectories.

The grouped ledger v10 benchmark covers 12 ledger instances and 144 evaluation orders. Each instance also has 20 training histories. To inspect one evaluation order or verify a complete run, use Python 3.10 or later from the repository root.

```sh
python -B -m report_refresh_env show --mode grouped --instance R01 --case T01 --condition direct
python -B -m report_refresh_env show --mode grouped --instance R01 --case T01 --condition given_rules
python -B -m report_refresh_env verify --mode grouped
python -B -m report_refresh_env.replay_baseline
```

Qwen3-4B completed 14 of 144 orders (9.7%) with the public work order alone and 135 of 144 (93.8%) with the instance rules. The [baseline](../../../report_refresh_env/baselines/qwen3_4b_v10/README.md) includes the recorded actions, episode grades and generation settings. The [v10 design](../../../report_refresh_env/RECONCILIATION_DESIGN.md) describes the paired orders and dependency graphs.

## Empty workbook orders

The default order set is `empty_workbook_v1`. A certified ledger extract is available and the workbook contains zero worksheets. Each order names its report pack and required reconciliation section. The agent has one creation slot and three tool calls. It must create one supporting worksheet and publish the pack. Creating the wrong worksheet uses the slot. Publication accepts only the worksheet required by the instance policy and ends the order. The shortest successful workflow takes two calls.

R01 and R02 share the same twelve [orders](../../../report_refresh_env/data/build/evaluation/QUESTIONS_12.json). Each template is identified by its local schedule code. The [private policies](../../../report_refresh_env/data/build/private/POLICIES.json) specify which schedule each section requires. In the first eight orders the required schedules differ across instances. Each of the four schedules wins twice per instance. The last four orders use shared requirements. Under `given_rules` the model receives the entire instance dictionary. Under `direct` it receives the same public instructions and order alone.

```sh
python -B -m report_refresh_env list
python -B -m report_refresh_env show --instance R01 --case T01 --condition given_rules
python -B -m report_refresh_env play --instance R02 --case T01
python -B -m report_refresh_env verify
```

The GPU runner `python -m report_refresh_env.run_direct` also defaults to build orders and accepts `--instance R01` or `--instance R02`. Select `--condition direct` or `--condition given_rules` and supply its usual model, GPU, settings and output arguments. For Python callers, `get_suite("build")` provides the same questions and sessions as the CLI. Verification tries direct publication and each possible creation followed by publication against both policies.

## Grouped ledger orders

The grouped ledger uses one fixed dependency graph for all twelve work orders of an instance. Each pair shares a header order and uses two different account catalog formats. T01 through T08 require different catalog operations in the two instances. T09 through T12 share the same shortest plans within the pair. Every control also has an identical public prompt in another pair that requires a different first processing tool. See the [six pairs, tasks and verification method](../../../report_refresh_env/RECONCILIATION_DESIGN.md).

```sh
python -B -m report_refresh_env show --mode grouped --instance R12 --case T01 --condition given_rules
python -B -m report_refresh_env play --mode grouped --instance R06 --case T01
python -B -m report_refresh_env verify --mode grouped
python -B -m report_refresh_env.verify_grouped_orders --out outputs/report_grouped_suite12_v10_local
```

The last command writes the public orders and a separate author report with all shortest plans, examples and paired replay outcomes.

### Training histories for grouped ledger v10

Each [instance directory](../../../report_refresh_env/data/grouped_training_v10/public/instances) contains `TRAINING20.jsonl` and its checksum contract. Give a learner only its own JSONL file. Each line follows the workshop history format: an initial work order, numbered actions with public observations and rewards, and a terminal grade. R01–R10 are successful attempts, and R11–R20 are failed attempts on the same ten starting orders with fresh IDs. For example, R05 and R15 contrast completing the last expansion before mapping with attempting the mapping immediately. The IDs in these files are local history numbers. Training uses separate supplier data, and no training inventory/goal combination occurs on any of the 144 evaluation orders.

```sh
python -B -m report_refresh_env.grouped_histories build
python -B -m report_refresh_env.grouped_histories verify
```

The verifier replays each released line on the ledger backend. Separately, it infers processing behavior from public stock, actions and receipts, ignoring history IDs, rewards and terminal scores. It considers every conjunction of visible output prerequisites and every fixed keep/add/remove effect for each visible output of a single-use tool. At every reachable processing state, all explanations consistent with the evidence must agree on which tools work and on their resulting inventories. Redundant transitive prerequisites can remain indistinguishable. Publication follows the shared environment contract and requires the requested output. For each held-out order, the complete set of shortest plans derived from this evidence must equal the set obtained by exhaustive execution on the physical ledger. Independent branches can yield several equally short answers.

The separate [author verification report](../../../report_refresh_env/data/grouped_training_v10/author/VERIFICATION.json) records the minimum and plan-set digest for every test order, and a public observation distinguishing each instance from every alternative released graph.

## Historical refresh orders

R01 is an executable English month-end close benchmark. The agent operates a single release candidate after one or more source corrections. Each call consumes a turn. Applied refreshes also spend work units. A refresh using a stale direct input irreversibly voids the candidate. Publication ends the order. Each case starts from its own frozen state.

From the repository root, use Python 3.10 or later and its standard library.

```sh
python -B -m report_refresh_env list --mode refresh --instance R01
python -B -m report_refresh_env show --mode refresh --instance R01 --case T01
python -B -m report_refresh_env show --mode refresh --instance R01 --case T07 --condition given_rules
python -B -m report_refresh_env play --mode refresh --instance R01 --case T01
python -B -m report_refresh_env verify --mode refresh
python -B -m unittest discover -s report_refresh_env/tests -v
```

`show` prints the exact initial actor messages. `play` prints those messages, reads one JSON action per line, and returns public observations followed by a grade at termination. For example, an inspection in T01 is entered as follows.

```json
{"action":{"name":"inspect","arguments":{"work_order_id":"report-R01-test-T01"}}}
```

The default system message follows the workshop contract. In `given_rules`, the `workshop` profile adds the workshop's five-field JSON reference. It maps each worksheet to all required direct inputs and each pack to all required current worksheets. The reference is shared across all twelve orders. To reproduce the clarified system message with either historical reference, use `--condition given_rules --rules-format prose` for the eight sentences or `--condition given_rules --rules-format table` for the arrow table. The GPU runner records the selected format in its manifest.

## Test package

For a reference-format diagnostic, `--condition given_rules --rules-format lineage` adds the transitive source-to-worksheet dependencies and instructions for tracking stale sheets to the workshop reference. All orders in an instance receive the same reference. The `direct` condition uses the common system prompt and public order alone.

The released R01 order set is `single_refresh_conflicts_v2`. Each order gives the agent one refresh slot and three calls. Eleven targets need one worksheet refreshed before publication. T11 can be published immediately. Supplied refreshes took place before the agent's first turn.

The actor-facing orders are in [QUESTIONS_12.json](../../../report_refresh_env/data/evaluation/R01/QUESTIONS_12.json). The adapter expands their listed tools into full schemas. Give the agent only `episode.messages()` and each step's `result["observation"]`. A test harness can open an isolated episode through `SuiteAdapter().session("R01", question)`. Terminal metrics follow the workshop keys, including `task_success`, `success_and_optimal`, `qualified_call_efficiency` and `necessary_output_process_score`.

For authors, [the private tasks](../../../report_refresh_env/data/private/R01/TEST_TASKS.json), [the frozen policy](../../../report_refresh_env/data/private/R01/MECHANISM.json) and [the answer key](../../../report_refresh_env/data/private/R01/ANSWER_KEY.json) are version-matched. The answer key records a representative optimal trace, its terminal grade and the number of legal optimal orders. The actor learns named-pack acceptance requirements and worksheet dependencies from the reference context when that condition supplies one. Local targets name their required worksheet directly.

T01–T08 have identical public orders in R01 and R02. Direct publication fails in both policies. Exactly one sheet refresh permits publication in each policy, and the two winning sheets differ. Verification runs all eight sheet choices and direct publication against both backends. The four candidate pairs each occur twice. T09–T12 retain their orders from `single_refresh_v1` and have identical optimal plans in both policies. R02 serves as the counterfactual for validation. The model evaluates R01.

The authoring definitions and independent shortest-path search are in [fixtures.py](../../../report_refresh_env/fixtures.py). `python -B -m report_refresh_env.fixtures` regenerates the frozen refresh files. `verify --mode refresh` reads them back, checks them against those definitions and replays every legal optimal trace through the same adapter and episode used in evaluation.
