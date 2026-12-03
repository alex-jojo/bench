# Plan Signed Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish a worksheet containing `store_totals` at the requested grain: one signed total for each period, store, and reporting-line combination.

## Possible Strategies
Work backward from `store_totals` to `mapped_rows`, then to the original postings and account lookup inputs needed for mapping. Use `starting_stock` and the latest `available_outputs` to skip work the supplier or a successful call already completed. If the requested totals are already present, publish without processing.

## Retrieved Lessons
- A recorded worksheet starting with only `base_worksheet` opened period, then store, then account. The final expansion exposed `source_rows`. This supports that route for the matching layout, not for every supplier worksheet.
- A supplied `account_index` can be reused. With the index present, dictionary loading has succeeded before account expansion; opening all groups without the index did not make dictionary loading legal in a separate recorded case.
- Mapping replaces `source_rows` with `mapped_rows`. Aggregation needs mapped detail and replaces it with `store_totals`. Aggregate for a totals order, not for a mapped-detail handoff.

## Execution Checklist
1. Confirm the target, starting stock, remaining work units, and remaining calls. For the base-only order, the full route uses seven processing calls and seven work units, plus one publication call. Nine calls leave room for at most one inspection if the full route is needed.
2. If original postings are needed and missing, open only the outermost remaining group. For the matching period → store → account layout, use `expand_period`, `expand_store`, then `expand_account`, skipping supplied or completed expansions. Check each receipt for the expected expansion and confirm `source_rows` is available before planning to map.
3. If mapping inputs are missing, use `index_accounts` when its prerequisites are established and `account_index` has not already been produced. Confirm the index is present before using `load_dictionary` for a missing `dictionary_attached`. When `source_rows`, `account_index`, and `dictionary_attached` are present and mapping has not run, use `map_lines`. Confirm `mapped_rows` is now available.
4. Use `aggregate` only after `mapped_rows` is available and only if the totals are still needed. Confirm the resulting `store_totals` corresponds to the requested signed totals by period, store, and reporting line. Use `publish` once the worksheet meets the order, and check `terminal.task_success` if reported.

## Cautions
A missing-output list does not establish the exposed group order or every prerequisite. Use `inspect` only if its worksheet state or history can resolve a material uncertainty that the order and receipts do not settle; inspection uses a call even though it uses no work units. Never test a prerequisite by attempting processing: an illegal or duplicate operation voids the only candidate. The current order’s operation history may omit supplier work, and an output consumed by mapping or aggregation is not a reason to rerun its producer. Publication ends the order.

Current observations and environment feedback always override this skill.