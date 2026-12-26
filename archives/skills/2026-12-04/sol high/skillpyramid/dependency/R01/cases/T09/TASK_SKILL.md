# Publish a Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `source_rows`: one original posting per row, with its period, store, source account, and signed amount. Preserve that row-level output through publication.

## Possible Strategies
Work backward from `required_output`. If the worksheet already meets the request, publish without processing. Otherwise, reuse supplier and completed outputs and open only the outermost remaining groups needed to expose `source_rows`. Recheck after each expansion; the requested output, not the number of expansions performed, determines when to publish.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies` and `dependency-r01-r17`: Plan from the required output, skip unnecessary processing, and verify acceptance in the publication result.
- `dependency-r01-r03` and `dependency-r01-r08`: In the recorded base-only worksheet, opening period, store, and then account exposed `source_rows` on the third expansion. A separate source-register order verified publication after the same sequence, but that worksheet had a supplied index and dictionary. Together, these cases support the three-expansion route for the matching layout without establishing a universal nesting order.
- `dependency-r01-r14` and `dependency-r01-r13`: Supplier operations count even if the order history is empty. A supplied index does not establish that an inner group is exposed.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and any current `available_outputs`. This order starts with only `base_worksheet` and explicitly lacks `source_rows`. Reserve one call for `publish`. Three expansions would use all three work units and, with publication, four of the five calls.
2. Use the matching recorded layout as the planning default: `expand_period` produces `period_expanded`, `expand_store` produces `store_expanded`, and `expand_account` produces `account_expanded`. Follow that order only while consistent with the current worksheet. Before each call, check that the expansion is needed, has not already been performed by the supplier or during the order, and opens the outermost remaining group.
3. After each expansion, check the receipt’s `available_outputs` and remaining resources. The matching route first exposed `source_rows` alongside `account_expanded`; do not treat an expansion marker alone as the deliverable. Use `inspect` only when it can resolve a material uncertainty that existing evidence does not settle. It uses no work units but costs one call, and it may not reveal group order.
4. Once `source_rows` is available and the worksheet meets the requested row shape, call `publish` without further processing. Confirm acceptance from the publication result (`terminal.task_success` when reported), not from a processing receipt.

## Cautions
- The initial tool list and the order of the requested fields do not establish group nesting. If feedback conflicts with the recorded route, reassess from the current state rather than probing with a processing call.
- Duplicate processing or a missing prerequisite voids the only candidate. With no work units left, processing cannot change the worksheet.
- Do not add `index_accounts` or `load_dictionary` to the matching raw-row route. Do not use `map_lines`, which replaces `source_rows`, or `aggregate`, which produces totals rather than original postings. Publication ends the order, so do not submit an intermediate worksheet.

Current observations and environment feedback always override this skill.