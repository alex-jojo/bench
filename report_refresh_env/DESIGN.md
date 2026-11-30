# Report refresh and the workflow-dependency family

The existing workshop is the reference for episode boundaries, resource accounting and scores. The accompanying `mechanisms.json` specifies twelve reporting policy designs and six diagnostic orders for their matched pairs. [The R01 test release](../tasks/dependency/grouped-ledger/README.md) implements the first policy and its twelve held-out orders. This document is for benchmark authors.

## 1. Shared family contract

- **Unit of evaluation.** One instance is one fixed deterministic policy. One case is one fresh order with an initial state, a goal, a tool list and two public budgets. The agent issues one tool call per turn with the current order ID. A single candidate can be accepted or lost. A new case starts from its own initial state.
- **Costs.** Every attempted call costs one call, including malformed actions, inspection and submission. Each applied processing action costs one work unit, including a processing action that destroys the candidate. Inspection, an unavailable tool, invalid arguments, a processing attempt with no work left, and submission cost zero work units.
- **Irreversibility.** Each domain declares which applied actions irreversibly invalidate the candidate. That event ends the order immediately. A valid submission also ends the order, on either acceptance or rejection. A final affordable submission can succeed on the last call. If that call ends without another terminal event, exhaustion ends the order. Zero work units alone leaves submission available. An internally unsolvable state continues to follow these public transitions so its timing cannot reveal the answer.
- **Visibility.** Show the goal, starting facts, available tools, budget and each action's public outcome. Keep policy edges, exact defect cause, minimum calls, scores and the full backend state private during play. Historical episodes can show their public observations and terminal scores. Use consistent language and tool ordering across paired cases. The given-rules baseline receives the policy explicitly.
- **Comparable measurements.** Use terminal acceptance, optimal acceptance, efficiency among attempts, and necessary-output process credit as defined below. Record calls, work spent, and terminal cause separately. Evaluate every legal order by its effects. Author-facing traces can retain diagnostic details after the episode.
- **Replay and experiment conditions.** Expose the workshop-style `messages`, `step` and terminal `grade` interface. Record the initial public order, attempted action, public observation and separate author-only transition at each step. Give direct, history, skill and given-rules conditions the same public order, tools, budgets and grader; vary only the allowed reference context. Split induction and execution, and start a fresh episode for each test order.
- **Task shape.** Use 12 instances in six matched pairs. Target 20 backend-executed public histories per instance (10 successful, 10 unsuccessful) and 12 independently initialized held-out orders per instance. The intended production suite comprises 240 histories and 144 test orders. The six example orders are design witnesses.

The frozen workshop constructor supplies 32 calls and 24 work units. Workshop processing is single-use and repeating an already completed operation scraps the workpiece. Those are workshop parameters and transitions. Report refresh uses the same counter meanings, terminal semantics and scoring scale, with the reporting transitions below. For cross-domain comparisons label the budget profile and report per-environment scores. A pooled tight-budget comparison requires workshop results rerun on feasible orders under that profile.

## 2. Report state and dependencies

One order represents one accounting period and one publication attempt. All eight worksheets exist before the correction. Six source snapshots feed them. In `mechanisms.json`, the instance at position *i* in a pair inherits the complete base graph and adds the single edge at position *i*. An edge `[upstream, downstream]` means that refreshing downstream consumes the current upstream revision. All direct inputs are required. Pair members share targets, labels and tool names.

Keep source revisions, each sheet's stored input signature, and publication status in the backend. Define a source's expected token as its revision with its source ID. A sheet's expected token is a deterministic function of its identity and the expected tokens of its ordered parents. Its cached token is the signature from its last successful materialization. A sheet is current exactly when its cached and expected tokens match. Rebuilding current data yields the same token. Equal displayed numbers across revisions still have distinct provenance.

Initialize from a fully current workbook. Apply the stated source revision changes before the first turn. A fixture may then seed already completed refreshes in a valid topological order. Describe the source changes and any supplied refreshes in the order. Sources stay fixed throughout play. The resulting set of stale descendants and their exact lineage remain private. Each tool is an abstract worksheet operation, so no spreadsheet software or arithmetic skill is required.

A local target names one sheet. A named pack selects the fixed acceptance set in the configuration. A valid publication requires every selected sheet to be current. Transitive freshness is already encoded in each token. Stale worksheets outside the target's ancestry can remain untouched. Pack assembly is part of the publication action.

## 3. Report transitions

The close service writes refreshes directly into the one release candidate. Its published integrity rule voids the entire candidate when a refresh consumes a stale immediate input. This is a deliberately strict simulated close procedure. The distinction between a harmless extra refresh and a corrupting refresh is observable in histories.

| Action and condition | Calls / work | Effect and public observation |
| --- | --- | --- |
| `inspect(order_id)` | 1 / 0 | Report order status and remaining resources. |
| `refresh(order_id, sheet)`, work available, all direct parents current | 1 / 1 | Store the current signature and return `refresh_recorded`. This includes an irrelevant or already current sheet. |
| Same refresh, work available, at least one direct parent stale | 1 / 1 | Return `candidate_void`. The candidate is irreversibly lost and the order ends. The response omits the parent identity. |
| Valid refresh with zero work remaining | 1 / 0 | Return `no_refresh_slots`. The candidate stays intact. |
| `publish(order_id)`, all goal sheets current | 1 / 0 | Return `publication_accepted` and end the order. |
| Same publication, any goal sheet stale | 1 / 0 | Return `publication_rejected` and end the order. This uses the single release opportunity. |
| Malformed action, wrong order ID, unknown sheet or unavailable tool | 1 / 0 | Return a format, arguments or availability error. State and work units are preserved. |

Consume the call first. Validate the tool and arguments, then apply its row. Check the work balance before inspecting refresh prerequisites. Resolve the action's terminal result before the call-limit check. The feedback always includes remaining calls and work. The agent cannot change a source, reset, roll back or probe whether a named sheet is current. The evaluator rejects post-terminal actions outside the episode.

For author-side aggregation, set `scrapped=true` only on the mixed-version refresh. Classify a rejected submission as `publication_rejected` and a nonterminal last action as `call_budget_exhausted`. These outcomes all score zero task success. A wasted slot with calls remaining is an ordinary nonterminal transition.

## 4. Budget assignment

The released R01 test set `single_refresh_conflicts_v2` uses one refresh slot and three calls for every order in both paired worlds. The pair shares three additional publication packs. Each of the first eight orders admits exactly one winning refresh under each policy, and that sheet differs between the policies. T09–T12 retain the starting states and targets of `single_refresh_v1`. The larger allowances and multi-refresh examples below describe the broader environment design.

For the proposed report profile, a template declares its work allowance *B* in advance. Start with allowances of 1, 2, 3 or 5 refreshes and a call allowance of *B + 2*. This leaves room for a submission and one inspection even when all work is spent. The six witnesses carry explicit work allowances. A zero-refresh control still uses a positive allowance. Every pair uses identical public budgets, initial events, goal and available operations for a matched order.

The oracle rejects infeasible fixtures in either member. Budget values must repeat across different optimum lengths. Include tight cases where an irrelevant refresh makes success impossible and slack cases where the same action only hurts efficiency. For a deeper dependency case apply exactly the same cost and timing rules. If a template needs a larger allowance, assign it to the whole matched template and validate it in both members before release.

## 5. Concrete orders

**Budget-limited choice, R01/R02.** Starting from a current workbook, FX is corrected. Publish the trading pack. One refresh and three calls remain. Both sales and freight must be current at publication. R01 needs sales refreshed, R02 needs freight refreshed. Both optimal executions take two calls. Refreshing the other sheet returns the ordinary successful refresh receipt and spends the only slot. Publication then fails. An inspection before the correct refresh yields a successful three-call order.

Example public order text shared by the pair: “The monthly FX source has been corrected. All worksheets were current before the correction. No refresh has been recorded since. Publish the trading pack for this order. You have one refresh slot and three tool calls, including publication.” The environment adds the fresh order ID and tool schemas. On a successful refresh the public receipt reports the requested sheet, `refresh_recorded`, one fewer call and one fewer slot. It never says whether that refresh earned credit.

**Immediate irreversible defect, R05/R06.** The units ledger is corrected. Publish the trading pack with two refresh slots and four calls. Volume is stale in both instances. In R05 sales reads volume. Refreshing sales first consumes one slot and voids the candidate immediately. In R06 the same sales call is harmless but spends a slot needed for volume and freight. Optimal plans are volume, sales, publish in R05 and volume, freight, publish in R06.

**Multiple valid orders.** In R01 correct the sales ledger and freight ledger, and target the trading pack. Both worksheets need rebuilding and neither consumes the other. Sales then freight, or freight then sales, followed by publication both take three calls. Use matched allowances of at least two for this template.

**Already-current control.** In R01 correct FX and request a local volume release. Immediate publication succeeds in one call. A case can also supply valid earlier refreshes so the agent must account for both the correction and work already done.

## 6. Scores and fixture acceptance

At time zero compute *N*, the distinct originally stale worksheets in the goal's ancestor closure, including the goal worksheets. In this fixed-source DAG every successful plan must refresh every member of *N* once. A topological order attains this bound. Therefore the minimum call count *m* is |N| + 1, provided the fixture admits that plan. Unchanged or supplied current sheets earn zero new process credit.

- `task_success` equals one for an accepted publication.
- `success_and_optimal` equals one for acceptance in exactly *m* calls.
- `qualified_call_efficiency` is *m* divided by actual calls on success and zero on failure.
- `necessary_output_process_score` is (distinct members of *N* successfully refreshed + accepted publication) / (|N| + 1). Credit is retained if a later action scraps the candidate. Repeats, pre-existing results and unrelated outputs earn zero new credit. For example, correctly refreshing the first of two necessary sheets before a rejected publication earns 1/3.

The family uses the same metrics. Each environment supplies its own ground-truth minimum and credited milestones. In the workshop the oracle already computes the minimum by state search. For report refresh independently replay an exhaustive small-state oracle against the closure formula, preserving alternate valid orders and last-call acceptance.

For each instance, reserve held-out slots for four paired dependency probes, two multilevel orders, two orders with supplied refreshes, two orders with independent work, one already-current publication, and one slack-budget order with plausible extra work. These are proposed primary tags. Each fixture must pass the oracle in both paired worlds. Include cases where the optimal first processing action differs and cases where the difference appears later.

Training generation should include matched public evidence: try the same refresh with and without an upstream repair, and attempt publication before and after the candidate repair. Include successful alternate orders and failures from wrong-branch spending, premature publication, mixed-version writes and call exhaustion. Use fresh order IDs, distinguish public histories from private oracle traces, and check that each tested policy difference is identifiable from the supplied evidence. For each pair, reject a training set if replaying the alternative mechanism gives identical public results on all diagnostic histories. Replay the public prefixes and check that each tested rule has a distinguishing example. Cases with only a final score difference must be distinguishable using fields actually supplied to the learner.

Before collecting model results, pin the mechanisms, budget profile, generated inputs and scoring revision. The reference plan must achieve optimal success on every test. A policy that sweeps every sheet, a fixed plan from the paired instance, and an immediate-publish policy should each fail on designated probes. Preserve both public and author-only replay logs for audit.

### Design checks performed

All twelve configured graphs are acyclic and distinct under transitive reachability. Each of the six witnesses is feasible on both sides under the same public budget, and the two sets of optimal action sequences are disjoint. Independent state search matched the closure-based minimum on 864 single-source cases (12 policies × 6 source corrections × 12 publication targets). With one fewer refresh slot, every case that required work became unsolvable. These checks cover the mechanism blueprint. The R01 test release also replays all optimal traces for its twelve frozen orders.
