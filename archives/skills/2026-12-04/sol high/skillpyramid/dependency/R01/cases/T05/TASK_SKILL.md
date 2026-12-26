# Plan Reporting-Line Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `mapped_rows`: one row per original posting, with a reporting line assigned from its source account. Reuse supplier work and preserve posting-level detail.

## Possible Strategies
Work backward from `mapped_rows`. If it is already present, publish without processing. Otherwise, plan to bring together `source_rows` and the account lookup outputs needed for mapping. Open only the outermost remaining group, and stop expanding when the source rows are available. Skip any processing whose output is already supplied or whose result is unnecessary for the deliverable.

## Retrieved Lessons
- The worksheet dependency planner uses starting stock and processing receipts to identify missing work. An empty order history does not mean the supplier did no processing.
- R03 established period → store → account nesting in the recorded layout. Opening account exposed `source_rows` without a prior index or dictionary. R05 and R10 showed that, with the index available and store open, the dictionary could be attached before account expansion. That ordering was legal, not mandatory.
- The dependency planner identifies indexing after store exposure as an inferred route, not a verified prerequisite rule. The successful mapping examples had source rows, the index, and the dictionary present; they do not isolate every enforced prerequisite.
- R08 and R17 reinforce stopping at the requested row format. Mapping replaces `source_rows`; aggregation replaces `mapped_rows` with `store_totals`.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the latest `available_outputs`. In the period-only starting state, `period_expanded` is supplied; do not call `expand_period`.
2. For the evidenced nesting, use `expand_store` when store is outermost. Check its receipt for `store_expanded` and confirm account is next. Use `expand_account` when account is exposed and source rows are still missing; check for both `account_expanded` and `source_rows`. Do not assume this nesting if current feedback indicates otherwise.
3. If the dictionary is missing and lookup preparation is needed, obtain only the missing outputs. Use `index_accounts` once its prerequisites are supported and verify `account_index`; then use `load_dictionary` and verify `dictionary_attached`. Reuse a supplied index or dictionary rather than rerunning its producer.
4. For the period-only stock, a planned route is `expand_store` → `expand_account` → `index_accounts` → `load_dictionary` → `map_lines` → `publish`, subject to the state checks above. This composition uses five work units and six calls, leaving one call out of seven. Use `inspect` only if the existing evidence leaves an uncertainty that inspection can resolve; it costs a call but no work units. Reserve the publication call.
5. Call `map_lines` only after verifying `source_rows` and the required lookup outputs. In the evidenced mapping state, both `account_index` and `dictionary_attached` are present. Verify that the receipt shows `mapped_rows`, then call `publish` without further processing. Confirm acceptance from `terminal.task_success`, not from processing rewards.

## Cautions
Do not probe prerequisites with processing calls. A duplicate operation, including one already performed by the supplier, or an operation with a missing prerequisite voids the only candidate. With no work units left, a processing attempt spends a call without changing the worksheet. Never call `aggregate` for a `mapped_rows` handoff: even when legal, it removes the required detail. Publication ends the order.

Current observations and environment feedback always override this skill.