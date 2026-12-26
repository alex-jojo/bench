# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured-data-aggregation task requiring period/store/reporting-line totals from financial worksheets

## Possible Strategies
1. Expand outermost groups (store, period) to unlock nested data
2. Expand account group to expose source rows for mapping
3. Map postings to reporting lines using pre-attached dictionary
4. Aggregate by period, store, and reporting line
5. Publish when store_totals is complete

## Retrieved Lessons
- From dependency-r09-r07: Optimal sequence of load_dictionary → map_lines → aggregate → publish when expansions are pre-existing
- From group-expansion-data-processing-workflow: Standard expand→map→aggregate flow for structured data
- From dependency-r09-r06: Mapping requires dictionary attachment and account expansion prerequisites

## Execution Checklist
1. [Verify] Confirm starting_stock contains base_worksheet, account_index, dictionary_attached
2. [Expand] Apply `expand_store` to generate store_expanded (required for aggregation context)
3. [Expand] Apply `expand_period` to generate period_expanded (required for grouping context)
4. [Expand] Apply `expand_account` to generate account_expanded and expose source_rows
5. [Map] Apply `map_lines` to assign reporting lines to source_rows (requires dictionary_attached)
6. [Aggregate] Apply `aggregate` with grouping keys: period, store, reporting_line
7. [Publish] Submit via `publish` when store_totals is available and work_units ≥ 0

## Cautions
- Work unit budget (5 units) exactly matches required operations (expands ×3 + map + aggregate)
- Cannot reuse supplier-provided outputs - verify initial_observation for available_outputs
- Aggregation requires mapped_rows output which depends on successful map_lines
- Must expand all three groups (store, period, account) as they are all missing from starting_stock
- Publication will fail if any required grouping key (period, store, reporting_line) is missing from aggregation

Current observations and environment feedback always override this skill.