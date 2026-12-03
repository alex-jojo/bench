# Publish Ledger Totals from Supplied Worksheet Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `store_totals` with one signed total per period, store, and reporting line. Reuse supplier work, preserve the only release candidate, and spend calls only on missing dependencies and publication.

## Possible Strategies
Work backward from `store_totals` through `mapped_rows` to the original postings and mapping inputs. Stop tracing a dependency when its output is already available. For a worksheet with only `base_worksheet` and `period_expanded` supplied, the evidence-supported plan is to open the store and account groups, build the account index, attach the dictionary, map the postings, and aggregate. This combines routes tested on related worksheet states; it is not a verified end-to-end run for this exact stock.

If all six processing steps are needed, they consume six work units. With eight calls available, that leaves one call for publication and at most one for inspection. Skip inspection when the order and receipts already establish the next legal step.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies`: Plan from the output that must be present at publication, not from tool-list order. Reuse available outputs and reserve the publication call.
- `dependency-r01-r03` and `dependency-r01-r12`: In the recorded layout, store was exposed after period, and opening account after store exposed `source_rows`. In the matching period-only stock case, those two openings did not produce an index or make dictionary loading legal. Build the missing index before loading the dictionary; the failed load did not identify its exact failed prerequisite.
- `dependency-r01-r05` and `dependency-r01-r10`: Mapping succeeded with `source_rows`, `account_index`, and `dictionary_attached` present. Dictionary loading succeeded before account expansion when the index was supplied, so do not treat account expansion as a universal prerequisite for loading.
- `dependency-r01-r17`: Do not aggregate before mapped rows exist. Aggregation would be wrong for a mapped-detail handoff, but replacing mapped rows with totals is appropriate here.

## Execution Checklist
1. Confirm `required_output` is `store_totals` and the requested grain is period, store, and reporting line. If the worksheet already meets the request, use `publish` without more processing. Treat supplied `period_expanded` as completed work; do not use `expand_period` again.
2. For matching period-only stock, use `expand_store` when store is the exposed outermost group. Check for `store_expanded`, then use `expand_account` when account is exposed. Check for `account_expanded` and `source_rows`.
3. If `account_index` is missing and its producer has not run, use `index_accounts` once its prerequisites are established. Confirm `account_index` is available before using `load_dictionary` for missing `dictionary_attached`. Do not use dictionary loading to test whether the index is necessary.
4. Once `source_rows`, `account_index`, and `dictionary_attached` are available, use `map_lines` if mapping is still needed. Confirm that `mapped_rows` replaced `source_rows`.
5. With `mapped_rows` available and aggregation still needed, use `aggregate` for the work order’s grouping. Confirm that `store_totals` replaced `mapped_rows` and that the available feedback supports the requested signed totals at the full period–store–reporting-line grain.
6. Use `publish` as soon as the deliverable is ready. Confirm acceptance from terminal `task_success`, not from a processing reward.

## Cautions
Update both the current output list and the record of processing already performed after each receipt. Supplier work may not appear in the order’s operation history, and consumed outputs may no longer appear in `available_outputs`; neither absence authorizes a rerun. Duplicate processing or a missing prerequisite can permanently void the only candidate. Do not guess group exposure from names or use processing calls as probes. Use `inspect` only if it can resolve a material state uncertainty while preserving enough calls for the remaining work and publication. Inspection and publication use no work units but each costs a call; processing with no work units left cannot advance the worksheet.

Current observations and environment feedback always override this skill.