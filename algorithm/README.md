# Skill induction algorithms

- [EASE history replay](ease_replay.md)
- [SkillState Predict Cross v2 with first-proposal L2](skillstate/README.md) for [Boolean classification](skillstate/README.md#boolean-classification), GB, MR v2, OL v3, [state prediction](skillstate/STATE_PREDICTION.md) and dependency tasks

## SkillState

`skill_state` learns one skill per benchmark instance from public training trajectories in their published order. It saves competing drafts and their evidence each round. MX01 uses one `assign_priority` decision and P01 uses one `predict_click_effect` decision. For these tasks each alternative supplies a complete policy for the same output.

Before learning from a trajectory, Python takes the action order, arguments and feedback directly from its indexed public events. Each separate terminal receipt is attached to the last action with its original event ID. The extraction model supplies initial facts, post-action observations and evidenced changes in fixed slots keyed by action ID. Python checks their citations and merges them with the recorded steps in chronological order. The validated reconstruction is saved as `trajectory_state` alongside `original` and `events` in `evidence/<case>.json`. Proposals and replay reuse this same reconstruction and its source events.

Each post-action observation records the scope and completeness of the evidence. A nonempty `state_changes` list identifies evidenced changes, an empty list records confirmed absence of change across the tracked public state, and `null` leaves change undetermined. Native Boolean correctness receipts leave change undetermined. If a proposed change has equal values or a comparison lacks before-state evidence, `excluded_changes` records its index in the model reply and the reason for exclusion. A later observation can establish a value even when the step responsible for a change is unknown.

Candidate generation uses the native Qwen baseline system prompt verbatim. A proposal with one trajectory uses the `qwen_twenty` prompt. A proposal with multiple trajectories uses the `qwen_one` prompt. The user message supplies the evidence selected for the proposal, prior feedback, and the structured output instructions.

Each replay request uses one public training episode. For a single rule the model identifies the trigger and expected behavior, checks the observed input, and compares a concrete prediction with the recorded outcome before giving a verdict. For a whole draft the model returns a comparison for each observation ID and cites the applicable draft line, if any. Python computes the verdict from these comparisons. Any validated contradiction gives conflict. Otherwise an unexplained observation gives unknown, an exercised match gives support, and context alone gives unknown. The round state records the decisive observation and the compared instructions. The learner uses these judgments to select drafts and request revisions. Held-out scores measure the resulting skill separately.

Replay compares every observed variable covered by a prediction and attributes feedback to the action, transition or terminal goal evaluated by the public protocol. For P01, Python supplies the complete list of changed cells for each pair of fully observed boards, indexed by its original step ID. An empty list means the boards have identical colors. A missing step entry means a complete color comparison was unavailable.

### Run extraction

Install the benchmark from the repository root with `python -m pip install -e .`. The extraction config supplies the model endpoint, tokenizer, and generation settings. Use a fresh output directory for each run.

```sh
python -m skill_experiments.family_skills boolean MX01 extract --method skill_state --config run-config.json --out runs/skill-state/MX01
```

The same command accepts `multi_select GB01`, `dependency W01`, and `state_prediction P01`. The default protocol for GB, PR, MR, and OL is interactive.

Each round records the top-ranked candidate in `CANDIDATE.md`. In `state.json`, `ranked_candidate` identifies that draft, `verification` lists publication blockers by candidate, and `verified` identifies the highest-ranking eligible draft or is null. Eligibility requires a whole-draft support judgment for every training episode seen so far and at least one exercised match for each line. The reader also flags incompatible instructions, self-refuting claims and advice that describes its own procedure as untested. Those findings block publication. Each eligible round writes `SKILL.md`. New evidence can revoke an earlier round's selection.

The output root saves the final state and ranked candidate. A verified final draft also produces `SKILL.md` and a `FROZEN.json` receipt with its hash and training verdict counts. Extraction reports `IncompleteSkill` if the final round has no verified draft. These judgments concern the observed training episodes.

### Extract condition/event/outcome triples

Run the standalone extractor on one public training trajectory with the same endpoint config:

```sh
python -m skill_experiments.family_skills dependency W01 extract --method skill_state_triples --case R01 --config run-config.json --out runs/triples/W01-R01
```

Omit `--case` to process all training trajectories for the instance.

The extractor indexes the public trajectory. A second model request writes a pre-action
state for every recorded agent action, in order.
In `cited_triples_v8` each action produces one triple, including repeated and failed actions.
The recorder copies that action and its arguments into `event.text` as JSON and stores
its single ID in `event.refs`. It validates the action count, order and identity before saving.
An explicit final submission has its own triple. A top-level `end_action` named
`automatic_*` is recorded in the final action's terminal result. All instances use this workflow.

Each `evidence/<case>.json` contains the original record, a timeline, an evidence index and
the validated triples. The index stores verbatim text facts with source IDs and JSON Pointers.
The catalog_ids_v1 indexing request supplies selectable IDs for JSON values and verbatim text
passages. The recorder resolves the selected IDs to their original sources, paths and text.
For additional opening context and per-step feedback it records which parts the model identifies
as agent-visible at the relevant time. An empty selection grants no visibility. Recorded
feedback remains available for auditing the outcome. Visibility and prose completeness require
semantic review. The validator checks source addresses, exact quotes, time boundaries, action
coverage, complete post-action references and the final `terminal_result` citation.

The extractor builds `outcome.refs` from every after-record of the cited action, in source
order, and appends `terminal_result` to the final action when present. It copies each complete
receipt into `outcome.facts` with the root JSON Pointer and renders `outcome.text` from those
values. The model returns only the action ID and pre-action state. A step with no recorded
result has empty facts and refs and the display text `Unknown`.

Archived triples can still be expanded with their original timeline and event boundaries.

The model writes the pre-event state as cited facts in
`condition.state_before`. The model selects minimal action-relevant facts from this instance or episode. An empty list is valid when visible evidence supplies no relevant facts. Each state fact needs evidence beyond public rule definitions. Each fact records concrete values and a `current` or
`last_known` status. References to selected portions of receipts and context resolve
through the case file's `visible_state_evidence`. The validator checks citation timing
and visibility. State completeness and factual interpretation require semantic review.
Condition also refers to the common opening, the explicit pre-action records
and the history strictly before the cited action. The opening records retain their original time.
When a later step has no explicit before-record, its current observation is empty and the latest
visible observations remain in the history. Use the stored index to expand a triple:

```python
from algorithm.skill_state_triples import expand_condition, expand_outcome

triple = record["triples"][0]
condition = expand_condition(record["timeline"], record["evidence_index"], triple["condition"])
outcome = expand_outcome(record["timeline"], triple)
```

A trajectory that exhausts validation retries records an error. The next trajectory still runs.
`summary.json` reports successful counts, failed case IDs and reasons, and overall status.

### Score a frozen skill

Set the evaluation endpoint and served model with the shared evaluator options or environment variables.

```sh
python -m skill_experiments eval boolean MX01 skill_state --skill-file runs/skill-state/MX01/SKILL.md --out runs/skill-state/MX01/eval
```

### Run the offline tests

```sh
python -m unittest algorithm.test_skill_state algorithm.test_skill_state_triples
```

### Extract field-based triples with Python

From the installed benchmark checkout, run:

```sh
python -m algorithm.python_triples --out triples.jsonl
```

The command reads the public training records for MX01, GB01, P01 and W01.
Use `--instance P01` to select one instance. Each JSONL row contains the projected
condition, event and outcome, the recorded action, action IDs and field sources.
`missing_outcome_fields` lists fields absent from the receipt. An observed empty
list is stored as `[]`. A recorded terminal result is attached to the final row.
All four projections share one traversal and run without a model endpoint.
