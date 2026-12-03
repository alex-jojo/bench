# Plan Worksheet Totals from Starting Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `store_totals` with one signed total per period, store, and reporting line. Preserve the only release candidate and reserve a call for publication.

## Possible Strategies
Work backward from the requested output: totals need mapped postings, and mapping needs original postings. Reuse the supplied account index and attached dictionary. If source rows are missing, open only the remaining groups needed to expose them, one outermost group at a time. If a later stage is already available and satisfies the order, skip its upstream processing.

## Retrieved Lessons
The worksheet dependency skill uses starting stock and processing receipts to choose the shortest legal route. A recorded base-worksheet case opened period, then store, then account; the last expansion exposed `source_rows`. Mapped-detail cases showed that a supplied index can be reused and that an attached dictionary does not substitute for source rows. A totals case successfully aggregated after mapping, while another candidate was voided when aggregation was attempted before mapped rows existed. These cases support the dependency sequence but do not prove that every supplier worksheet has the same nesting.

## Execution Checklist
1. **Reconcile stock and budget.** The stated order supplies `base_worksheet`, `account_index`, and `dictionary_attached`, but no expansions, source rows, mapped rows, or totals. Do not call `index_accounts` or `load_dictionary` for that stock. Use the latest `available_outputs` and operation history to track what is present and what has already run. Before processing, check that the action is unused, its prerequisites are met, and enough work units and calls remain for the rest of the route plus publication.
2. **Expose original postings if needed.** For the evidenced period → store → account layout, use `expand_period`, `expand_store`, and `expand_account` in that order, skipping supplied or completed expansions. Before each call, establish that its group is the outermost remaining one. After each receipt, confirm the expected expansion and check whether `source_rows` is available. Follow actual worksheet evidence if the layout differs.
3. **Map, then aggregate.** Once `source_rows`, `account_index`, and `dictionary_attached` are available, use `map_lines` and confirm that `mapped_rows` replaces `source_rows`. Use `aggregate` only once mapped rows are available and totals are the target. Confirm that `store_totals` replaces `mapped_rows` and matches the requested signed grouping.
4. **Publish at the target state.** As soon as the worksheet meets the deliverable, use `publish` and check the terminal result for `task_success: true`. If all three expansions are needed, the route uses five work units and six calls including publication. The seventh call is not needed unless `inspect` can resolve a material uncertainty that the starting stock and receipts do not settle.

## Cautions
Repeating supplier or order processing, or attempting processing with an unmet prerequisite, permanently voids the candidate. A missing output is not proof that its producer is unused: mapping and aggregation replace their inputs, and order history may omit supplier work. Do not infer worksheet nesting from report key order or assume `inspect` reveals nesting. Inspection costs a call even though it uses no work units. Do not probe with processing calls or treat successful processing as proof of publication acceptance.

Current observations and environment feedback always override this skill.