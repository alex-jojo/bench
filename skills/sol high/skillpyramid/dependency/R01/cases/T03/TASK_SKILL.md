# Plan Reporting-Line Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the original postings with a reporting line assigned to each source account. The required worksheet output is `mapped_rows`, and completion requires accepted publication.

## Possible Strategies
Work backward from `mapped_rows`. If it is already available and meets the work order, publish without processing. Otherwise, bring together the source rows, account index, and attached dictionary before mapping. Reuse anything supplied or already produced. Open only the outermost remaining group and only as far as needed to expose the source rows.

For the base-only order, the expected plan is three group openings, index creation, dictionary attachment, mapping, and publication. That uses six work units and seven of the eight calls, leaving one call for inspection if it resolves a material uncertainty.

## Retrieved Lessons
- `plan-worksheet-deliverable-dependencies` recommends planning from the exact output, tracking both current availability and prior processing, and reserving a call for publication.
- `dependency-r01-r03` verified that a matching base-only worksheet opened period, store, then account, with `source_rows` first appearing after account expansion. `dependency-r01-r08` observed the same sequence with an index and dictionary supplied. Neither establishes the nesting of every supplier worksheet.
- `dependency-r01-r05` and `dependency-r01-r10` verified that, with period and store open and the index supplied, dictionary attachment can precede account expansion. Mapping succeeded once the source rows, index, and dictionary were present. Those runs did not test building the index from base stock.
- `dependency-r01-r17` reinforces the stopping rule: aggregation is not a substitute for mapping and would remove the mapped detail required for this order.

## Execution Checklist
1. Read `required_output`, `starting_stock`, the initial observation, and any processing receipts. Track `available_outputs` separately from operation history: a supplier operation can already have been performed even if it is absent from this order’s history. If `mapped_rows` already satisfies the request, use `publish`.
2. If `source_rows` are missing, open the exposed groups. For the matching base-only layout, use `expand_period`, then `expand_store`, then `expand_account`. After each receipt, confirm the expected expansion and check for `source_rows`. Skip supplied or completed expansions and follow the current nesting if it differs from the recorded layout.
3. Once the source rows are exposed, use `index_accounts` if `account_index` is missing, the operation is unused, and the current state supports its prerequisites. Confirm `account_index` in the receipt. With the index present, use `load_dictionary` if `dictionary_attached` is missing and loading is legal and unused. Confirm the attachment. This ordering does not assume that reaching source rows is a prerequisite for indexing or dictionary attachment.
4. Confirm that `source_rows`, `account_index`, and `dictionary_attached` are present, mapping has not already been performed, and there is a work unit for mapping plus a call reserved for publication. Use `map_lines` and confirm that `mapped_rows` is available. The disappearance of `source_rows` is expected.
5. Use `publish` as soon as the worksheet meets the request. Confirm `terminal.task_success: true`; a successful processing receipt is not publication acceptance.

## Cautions
Duplicate processing and missing prerequisites permanently void the only candidate. Never use processing to probe legality, and do not retry an operation just because its output is absent. Use `inspect` only if the work order and receipts leave a material state question that inspection can answer. Inspection and publication each cost a call but no work units; processing with zero work units has no effect. Do not use `aggregate` for this deliverable: it replaces `mapped_rows` with `store_totals`. The seven-call base-only route is a plan composed from retrieved evidence, not a verified end-to-end run for this order.

Current observations and environment feedback always override this skill.