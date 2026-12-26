# Plan Reporting-Line Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Publish `mapped_rows`: the original postings with reporting lines assigned, not raw `source_rows` or aggregated `store_totals`.

## Possible Strategies
Work backward from `mapped_rows`. Reuse supplied outputs and successful processing rather than rerunning their producers. If source rows are missing, open only the exposed outermost remaining group, checking each receipt until `source_rows` appears. Build the index and attach the dictionary only if missing. If `mapped_rows` is already present and meets the order, publish without processing.

## Retrieved Lessons
- The worksheet dependency planner uses `starting_stock` and receipt `available_outputs` together. An empty order history does not mean the supplier did no work.
- The R03, R05, and R10 cases show that account expansion exposes `source_rows` in the matching period–store–account layout. R05 and R10 also show that, with the index present and period and store already open, dictionary attachment can precede account expansion; it need not.
- R08 and R17 distinguish raw postings, mapped detail, and totals. Stop at the requested output: mapping replaces `source_rows`, and aggregation replaces `mapped_rows`.

## Execution Checklist
1. Confirm `required_output` is `mapped_rows`. Record `starting_stock`, current `available_outputs` if provided, and remaining resources. Reserve one call for publication.
2. For the matching start state—`base_worksheet`, `period_expanded`, and `store_expanded` supplied, with account detail, index, and dictionary missing—use this receipt-checked route:
   - `expand_account` once the account group is exposed. Verify `account_expanded` and `source_rows`.
   - `index_accounts` if `account_index` is missing. Verify `account_index`.
   - `load_dictionary` if `dictionary_attached` is missing, with `account_index` present. Verify `dictionary_attached`.
   - `map_lines` with `source_rows`, `account_index`, and `dictionary_attached` available. Verify that `mapped_rows` replaces `source_rows`.
   - `publish` while `mapped_rows` is available. Confirm acceptance from the terminal result (`task_success: true`).
3. This route is expected to use four work units and five of the six calls. Use `inspect` only if the work order and receipts leave a material uncertainty that inspection can resolve. It uses a call but no work units.

## Cautions
Never repeat supplier-completed or order-completed processing, and never probe prerequisites by attempting an operation: either mistake can void the only candidate. Do not repeat the supplied period or store expansions, or assume the same nesting on a different worksheet. If a receipt does not show the expected output, re-evaluate before making another processing call. Do not use `aggregate` for mapped detail. Publication is terminal; a successful processing receipt is not proof of acceptance.

Current observations and environment feedback always override this skill.