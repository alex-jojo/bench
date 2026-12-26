# Preserve Source Posting Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `source_rows`: one original posting per row with its period, store, source account, and signed amount. Preserve those rows through publication.

## Possible Strategies
Work backward from `source_rows`. If the worksheet already contains the requested rows, publish without processing. Otherwise, open only the groups still needed to expose them, in outermost-first order. Count supplier outputs as completed work even if the current order’s operation history is empty.

For the supplied order, `period_expanded` is already present and `source_rows` is missing. If the worksheet follows the recorded period → store → account layout, the shortest route is `expand_store` → `expand_account` → `publish`: two work units and three calls. The fourth call is available for inspection only if it can resolve a material uncertainty.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies` and `dependency-r01-r17`: Let the requested output determine which processing is needed. A successful processing receipt is not proof of accepted delivery.
- `dependency-r01-r14`: An empty order history does not make a supplier operation safe to repeat. Use starting stock and current outputs as well as operation history.
- `dependency-r01-r08` verified that `source_rows` appeared after opening period, store, and account in that order, and that publishing those rows succeeded. `dependency-r01-r03` recorded the same row appearance on a worksheet without a supplied index or dictionary. This supports an expansion-only route for the matching layout.
- `dependency-r01-r13` showed that opening account immediately after period could void the candidate. The recorded cases support store next in the matching layout, but starting stock alone does not prove the nesting.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and any current `available_outputs`. Credit `period_expanded`; do not call `expand_period` again. Reserve one call for `publish` and one work unit for each remaining opening.
2. Identify the outermost closed group from current evidence. Use the recorded period → store → account layout as the supported route where it fits the worksheet. If exposure is materially uncertain, use `inspect` only when its output can help resolve the uncertainty and the remaining budget still covers processing and publication.
3. When store is the next exposed group, call `expand_store` and confirm `store_expanded` in the receipt. Check for `source_rows` before doing anything else. If the rows are still missing and account is now exposed, call `expand_account` and check that the receipt shows `account_expanded` and `source_rows`.
4. Once `source_rows` is available and meets the original-posting requirement, call `publish` without further processing. Confirm acceptance from the terminal result, using `task_success` when reported.

## Cautions
Duplicate processing or a missing prerequisite permanently voids the only candidate. Do not use processing to probe uncertain nesting. Inspection costs a call and may not reveal group exposure. Do not add `index_accounts` or `load_dictionary` without evidence of a required prerequisite. Do not call `map_lines` or `aggregate` for this deliverable: mapping removes `source_rows`, and aggregation produces totals rather than original postings. Publication ends the order, so intermediate expansion outputs alone are not a reason to publish.

Current observations and environment feedback always override this skill.