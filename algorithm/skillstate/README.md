# SkillState Predict Cross v2 + L2 No Replay v2

For Board, Tank, Queue Editor and Rail Junction, see the
[one-step state prediction guide](STATE_PREDICTION.md).

This writer learns an action policy from the 20 public training trajectories
of one instance. Install the package with `python -m pip install -e ".[skillstate]"`.
The writer uses a local vLLM server with the served model name `Qwen3-8B`, a
32,768-token context window, thinking enabled and structured JSON output.
The examples assume physical GPU 0, port 19210 and an available `nvidia-smi`.
Use a fresh output directory when changing inputs or verification settings.

## Predict Cross prompts

For GB, PR, MR and OL, the L1 writer summarizes the evidence in one English
Markdown paragraph per bucket. It reports condition counts, action arguments,
observed effects and supporting case and action IDs. The writer receives
standard JSON with spaces after commas and colons. Predict Cross then checks
the draft against immediate rewards. The other families ask for a condition
and its predicted result during drafting. Rows within a bucket share an
outcome by construction, so agreement alone cannot establish a universal rule.

The four families share [instructions for checking a skill](l1_prompts.py).
Blind prediction asks for `null` when the skill leaves the answer open.
Boolean cards also use blind prediction across buckets. The other families
ask the cross reviewer for a quoted claim or `uncertain` when no claim is testable.
For example, a card containing only `priority-determination` supplies no rule.
Rewrites compare recorded examples with verified counterexamples and discard
unsupported explanations. These are model instructions. The scorer still
compares submitted predictions with observed outcomes and records abstentions
as unknown.

| Family | Fresh L1 prompt version | Blind target |
|---|---|---|
| Boolean | `boolean_correct_predict_text_v3` | Correctness of the submitted label |
| Multi-select | `condition_counts_with_case_outcomes_v2` | Immediate reward for the concrete action |
| Dependency | `dependency_inventory_predict_v3` | Immediate operation status |
| State prediction | `state_transition_predict_v4` | Complete next state |

The L1 manifest records the draft prompt version. Multi-select inputs without
case outcomes use `condition_counts_model_skill_v1`. Verification fingerprints
include the prediction, review and rewrite instructions. Reusing archived
cards skips induction for those cards.

## L2 evidence checks

With `--no-replay`, all four families share one [L2 system prompt](llm_replay/l2_prompts.py).
The user message supplies public environment definitions, the family-specific
output instructions and training evidence. The writer first checks whether
overlapping L1 skills predict incompatible outcomes. It sets conflicting claims
aside and derives the rule from the original input, action and observed result.
It checks the triples even when the L1 skills agree. Boolean writers express
uncertainty in their own words. The other families use the `unresolved` field.
These checks are instructions to the writer. They add no replay or model calls.
The library manifest records the system message and reference fingerprint
in `l2_context_sha256`. Use a fresh output directory for a changed prompt.

## Boolean classification

The Boolean writer uses the [public Boolean definitions](../../experiments/skill_experiments/bool_protocol.py)
and the four allowed labels of the current instance. Each environment has 12 instances.

| Prefix | Observation | Decision | Allowed mixed condition |
| --- | --- | --- | --- |
| MX | Email | Priority | `(X AND Y) OR Z` |
| OD | Order | Promotion | None |
| CO | Changed file path | Owning team | `X AND (Y OR Z)` or `X OR (Y AND Z)` |
| HT | Trip itinerary | Contract hotel | `X AND (Y OR Z)` or `X OR (Y AND Z)` |

Prepare all 48 instances and inspect the plan on the CPU. The second command
writes `runs/boolean-cross/plan.json`. Neither command calls a model.

```sh
python -m algorithm.skillstate.python_replay.prepare_suite runs/boolean-cross/inputs --family boolean
python -m algorithm.skillstate.llm_replay.prepare_event_suite runs/boolean-cross \
  --family boolean --l1-check predict_cross --boolean-no-replay
```

Run the writer for one instance. To switch instances, change `CO01` in both
positions and use the matching prefix in the bucket filename.

```sh
python -m algorithm.skillstate.llm_replay.synthesize_event_l2 CO01 \
  --family boolean --gpu 0 --port 19210 --workers 4 \
  --buckets runs/boolean-cross/inputs/boolean/CO-buckets.json \
  --output runs/boolean-cross/CO01 --verify-l1 --l1-check predict_cross \
  --l1-rewrites 3 --no-replay --max-reflections 0
```

1. [L1 induction](boolean_evidence.py) groups inputs by submitted label and
   correctness. Each card proposes a testable hypothesis using facts a through f.
   A correct submission confirms a winner. A rejection excludes only the
   submitted label for that input.
2. [Predict Cross](llm_replay/l1_prediction.py) uses the same blind prediction
   for every record in the instance. The model receives only `skill`, `input`
   and `submitted` after the public instructions. It predicts whether the
   submitted label wins. A definite winner excludes all other labels. A rule
   that only excludes one label leaves the others open. For CO01-006, each
   round has two in-bucket and 18 cross-bucket predictions.
3. [L2](llm_replay/boolean_policy.py) considers all selected cards, all 20
   observations and all four options, including any option never submitted.
   The first complete response is the solver reference. The writer adds no
   headings, branch templates or example layouts.

The scorer compares each Boolean prediction with the recorded `correct`.
For example, if the skill selects P3 and the record rejected P1, the predicted
correctness of P1 is `false`. This agrees with the feedback. Only definite
mismatches enter `cross_feedback` for a rewrite.

All in-bucket predictions must be definite and correct. Cross-bucket `null`
counts as `unknown` and does not block a pass. A passing draft can therefore
have no definite cross predictions. Check `cross_coverage.predicted` against
`cross_coverage.total` in the round scores and selected L1 receipt.
Drafts rank by most in-bucket matches, fewest cross conflicts, then fewest
cross abstentions. The writer allows up to three rewrites.

L1 drafts, L1 rewrites and L2 synthesis use free text. The public condition
syntax describes the task. The model chooses how to express its skill.
Only blind predictions have a response schema for scoring.
The writer preserves the skill text inside its JSON records and publishes
it unchanged in both `SKILL.md` and `SKILL_LIBRARY.md`.

Use a fresh plan and output directory. The algorithm suffix is
`_boolean_free_text_v3`. The Boolean L1 check is `l1_boolean_blind_cross_v1`,
with `correct` as the target. The single `submitted:*` group selects round 0
with replay disabled. Reproduce older runs with their original revision.
Use the shared classification evaluator with a separate solver endpoint.

```sh
python -m skill_experiments eval boolean CO01 skill_state \
  --skill-file runs/boolean-cross/CO01/L2/boolean/CO01/SKILL.md \
  --base-url http://127.0.0.1:19211/v1 --model Qwen3-4B \
  --tokenizer /path/to/Qwen3-4B --feedback hidden --case-workers 8 --test-tokens 8192 \
  --out runs/boolean-cross/CO01-eval
```

## Gift boxes, meeting rooms and onboarding letters

The three environments share L1 extraction, blind reward prediction,
same-action counterexample checks and up to three rewrites. L2 receives
one group per catalog ID with its verified cards, public observations and
all 20 completion records. The existing selection prompt checks successful
final sets and first-use rewards. Submission stays outside the learned actions.

| Environment | Action | Completion | Policy wording |
| --- | --- | --- | --- |
| GB | `pack(item)` | `seal()` | Include / Skip |
| MR v2 | `enable_device(device)` | `ready()` | ON / OFF |
| OL v3 | `add_section(section)` | `submit()` | Include / Skip |

Prepare the current public histories and run the writer for MR01 from the
repository root. Change both occurrences of the instance ID and the bucket
file prefix together for a different store, venue or company.

```sh
python -m algorithm.skillstate.python_replay.prepare_suite runs/selection/inputs --family multi_select
python -m algorithm.skillstate.llm_replay.synthesize_event_l2 MR01 \
  --family multi_select --gpu 0 --port 19210 --workers 4 \
  --buckets runs/selection/inputs/multi_select/MR-buckets.json \
  --output runs/selection/MR01 --verify-l1 --l1-check predict_cross \
  --l1-rewrites 3 --no-replay --max-reflections 0
```

Check `L2/multi_select/MR01/manifest.json` under the output directory for
the algorithm suffix `_gb_mr_ol_proposal_only_v2`, L1 target `reward`,
`replay: false` and eight selections at round 0. The sibling `SKILL.md`
contains the compact decisions. The writer validates their structure.
Accuracy requires separate evaluation.

To plan the full multi-select suite, pass `--family multi_select`,
`--selection-no-replay` and `--l1-check predict_cross` to
`algorithm.skillstate.llm_replay.prepare_event_suite`. The selection switch
applies only to GB, MR and OL. Use the recorded revision and training format
when reproducing archived experiments. The current MR and OL inputs use
structured histories. Regenerate buckets and skills when switching from chat.

## Supplier review

Within each PR instance, L1 groups inspections by the normalized action
(`inspect` with its `check_id`) and immediate `reward`. The current application's
ID is bound to the work order. Each member retains its original action,
`observations["observation.finding"]` and `state_diff`. These fields can vary
within a bucket. Cross checks compare different rewards for the same check.
`submit_report` remains completion evidence.

Regenerate PR buckets and L1 cards in a fresh directory after this change.
Use the recorded revision and inputs for archived runs.

## Dependency tasks

The dependency writer supports component upgrade (`CU`), floor plan (`FP`),
grouped ledger (`R`) and workshop (`W`), IDs 01 through 12. Use
`--family dependency` to distinguish ledger IDs from railway IDs.

The [dependency inputs](inputs/dependency/) contain 690 L1 buckets for the
48 instances. The [coverage summary](inputs/input-summary.json) lists the
record counts for each instance. Use the checked-in buckets directly.

```sh
python -m algorithm.skillstate.llm_replay.synthesize_event_l2 CU02 \
  --family dependency --gpu 0 --port 19210 --workers 4 \
  --buckets algorithm/skillstate/inputs/dependency/CU-buckets.json \
  --output runs/cross/CU02 --verify-l1 --l1-check predict_cross \
  --l1-rewrites 3 --no-replay --max-reflections 0
```

For a different instance, change the instance ID, bucket file prefix and
output directory together. For example, `R01` uses `R-buckets.json`.
To reproduce the buckets, their source triples and the coverage summary from
the public training trajectories, run the following command.

```sh
python -m algorithm.skillstate.python_replay.prepare_suite runs/cross/inputs --family dependency
```

Fresh dependency bucket files record `dependency_profile` as
`operation_status_delta_v1`. Regenerate the inputs and L1 cards in a fresh
directory when switching profiles. Existing v5 bucket files without this field
retain their original grouping for archived runs.

Within each instance, L1 groups calls by action and argument bindings, immediate
`operation.status`, inventory additions and removals, and other observed changes
such as resource costs or termination. A matching work order ID refers to the
current order. Each member keeps its concrete call, pre-call inventory and
terminal feedback. The first call uses the public opening stock when it can be
decoded completely. An unknown opening leaves the inventory change unknown.

For example, all eleven `build_wall_footprints` calls in FP02 add only
`wall_footprints` and consume one call and one work unit. They share one card.
The R17 opening includes `door_positions` and R08 lacks it at step 4, so the
card has evidence that this item can be absent on a successful call.

During L1 verification, predictions, cross-bucket checks and rewrites share
the writer's `--workers` request limit. Records from a single card can use
all four slots. The writer collects responses in input order and waits for
the card's full round before rewriting it. Cached responses keep their
original record paths. With one writer per GPU, seven GPUs running four
requests each allow up to 28 concurrent requests.

### How the dependency writer works

1. The writer produces an L1 observation card for each action and effect
   bucket. The dependency prompt distinguishes the available inventory,
   the requested product, the immediate operation status and final task success.
2. Predict Cross v2 tests each card on its own records. It supplies the
   pre-action state and action and withholds the recorded operation status.
   It also checks records in other buckets of the same action for
   counterexamples. The model can revise each card up to three times.
   Drafts rank by correct in-bucket predictions, then by fewer counterexamples
   and fewer uncertain reviews. Ties keep the earlier draft. The manifest
   records any unresolved cards.
3. L2 groups the selected cards and their training evidence by action.
   `--no-replay` publishes each group's first valid proposal at round 0.
   The L1 checks still run. The writer skips L2 replay and reflection.

## Shared round-zero validation

Both v2 proposal protocols reserve bucket IDs for
`supporting_buckets`. If a condition uses a training identifier, the
next request can edit only the flagged `when` fields. Each response is
checked again within the existing three attempts for round 0. A repair
cannot change an effect, the action, the evidence list or an unrelated
condition. Branches with identical `when` and `effect` text after trimming
outer whitespace share one branch with all citations in first-seen order.
Different effects under one condition still fail validation. Use a fresh
output directory for the new version.

## Dependency outputs and evaluation

Paths below are relative to `runs/cross/CU02`.

| File | Contents |
| --- | --- |
| `L1/dependency/CU02/skills.json` | Original cards before verification |
| `L1-verified/dependency/CU02/skills.json` | Selected cards after verification |
| `L2/dependency/CU02/L1_LIBRARY.md` | Selected L1 cards rendered as Markdown |
| `L2/dependency/CU02/SKILL.md` | Assembled first-proposal L2 policy |
| `L2/dependency/CU02/manifest.json` | L1 checks, rewrite counts, unresolved cards and L2 selections |

Check the manifest for `status: completed`, L1 algorithm
`l1_bucket_prediction_cross_v2`, prediction target `operation_status`,
`replay: false` and `selected_round: 0` in every L2 selection.
Use the frozen policy with the shared evaluator. The example assumes a
separate Qwen3-4B solver on port 19211 and a matching local tokenizer.

```sh
python -m skill_experiments eval dependency CU02 skill_state \
  --skill-file runs/cross/CU02/L2/dependency/CU02/SKILL.md \
  --base-url http://127.0.0.1:19211/v1 --model Qwen3-4B \
  --tokenizer /path/to/Qwen3-4B --feedback hidden --test-tokens 8192 \
  --out runs/cross/CU02-eval
```

## Offline checks

These tests exercise Boolean, multi-select, dependency and state prediction prompts, ordered
feedback, the shared request limit, cache reuse and round-zero publication.
They use scripted model responses and require no inference server.

```sh
python -m unittest algorithm.skillstate.llm_replay.test_selection_policy \
  algorithm.skillstate.llm_replay.test_boolean_cross \
  algorithm.skillstate.llm_replay.test_l1_cross \
  algorithm.skillstate.llm_replay.test_dependency_cross \
  algorithm.skillstate.llm_replay.test_state_cross \
  algorithm.skillstate.llm_replay.test_l1_concurrency
```
