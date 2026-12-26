# Plan Posting-Preserving Ledger Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `store_totals` with one signed total per period, store, and reporting line. Each original posting must contribute exactly once, including separate year-end adjustments with identical signed amounts.

## Possible Strategies
Work backward from the required output. Aggregation uses mapped postings, and mapping uses the original rows with the account index and attached dictionary in place. Reuse supplier-provided and previously produced outputs. If the worksheet already meets the deliverable, publish it without further processing.

For the supplied order, all three group expansions and `source_rows` are already available. Only the index, dictionary attachment, mapping, and aggregation are missing. Their four distinct processing calls plus publication give a five-call plan using all four work units. The sixth available call is for inspection only if it can resolve a material uncertainty.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies`: Plan from the requested output and current worksheet state, not tool-list order. Check receipts after each operation and stop processing at the requested output.
- `dependency-r01-r09` and `dependency-r01-r14`: Reuse supplier work even when the current order’s operation history is empty. The account index links source accounts to supplier record keys; equal amounts do not establish that two postings are the same entry.
- `dependency-r01-r05` and `dependency-r01-r10`: Preserve one mapped row per original posting. Publish at `mapped_rows` for a detail order; for this totals order, use those rows as the input to aggregation.
- `dependency-r01-r03`: If another worksheet needs expansion, open only its exposed outermost group. Do not repeat expansions already supplied.

## Execution Checklist
1. **Check stock and budget.** Use `starting_stock` before the first call and the latest `available_outputs` thereafter. Track completed operations separately: an output removed by a later transformation does not make its producer safe to repeat. Reserve a call for publication. Use `inspect` only when the existing evidence leaves a question that could change the next action or the publication decision.
2. **Prepare the mapping inputs.** For the supplied state, use `index_accounts` and confirm `account_index` is available. Then use `load_dictionary` and confirm `dictionary_attached`. Skip either operation if its output is already available. Recheck the plan if a receipt does not show the expected state.
3. **Map each original posting.** With `source_rows`, `account_index`, and `dictionary_attached` available, use `map_lines`. Confirm that `mapped_rows` replaces `source_rows`. If feedback exposes row counts or record identities, check preservation before aggregating: mapping assigns a reporting line to each posting without merging entries or changing their signed contribution.
4. **Aggregate at the requested grain.** Once `mapped_rows` is available, use `aggregate` for the requested period–store–reporting-line grouping. Sum signed amounts, counting every posting once, not every distinct amount once. Confirm that `store_totals` replaces `mapped_rows`. If the receipt exposes grouping keys or values, check them against the request; the output name alone does not establish the grouping.
5. **Publish and confirm acceptance.** Once the available evidence shows the worksheet meets the deliverable, use `publish` without further processing. Check the terminal result for acceptance, such as `task_success` if reported.

## Cautions
A duplicate processing attempt or an attempt with a missing prerequisite voids the only candidate. Do not use processing calls to probe legality, and do not attempt processing with no work units remaining. Mapping and aggregation replace their inputs, so check posting preservation at the stage where the relevant detail is available. Do not invent tool parameters or claim row-level verification when feedback only lists outputs. A successful processing receipt is not publication acceptance.

Current observations and environment feedback always override this skill.