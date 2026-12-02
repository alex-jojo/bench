# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate store-level financial data by period and reporting line, ensuring the final worksheet contains `store_totals` with period/store-specific totals and completes publication.

## Possible Strategies
1. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to expose grouping structures needed for mapping and aggregation.
2. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to source postings after indexing accounts.
3. **Index Accounts**: Use `index_accounts` to link source accounts to supplier records, enabling accurate line mapping.
4. **Aggregate Totals**: Apply `aggregate` to generate `store_totals` after all prerequisite outputs are materialized.

## Retrieved Lessons
- **Tool-Driven Workflow**: Sequentially apply tools (`expand_period`, `index_accounts`, `map_lines`, `aggregate`) to generate required outputs and trigger publication.
- **Reporting-Line Mapping**: Ensure `expand_store` and `index_accounts` precede `map_lines` to validate reporting line assignments.

## Execution Checklist
1. **Inspect Worksheet**: Use `inspect` to confirm available outputs (e.g., `base_worksheet`) and missing prerequisites (e.g., `account_expanded`).
2. **Expand Period Group**: Apply `expand_period` to expose period-level data required for aggregation.
3. **Expand Store Group**: Apply `expand_store` to access store-level data for reporting line mapping.
4. **Index Accounts**: Use `index_accounts` to build a mapping index linking source accounts to supplier records.
5. **Map Reporting Lines**: Execute `map_lines` to assign reporting lines to source postings using the `dictionary_attached` dictionary.
6. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` for the requested period/store combinations.
7. **Publish Worksheet**: Use `publish` to submit the worksheet once `store_totals` is generated and all prerequisites are met.

## Cautions
- **Order Dependencies**: Ensure `expand_period` and `expand_store` occur before `map_lines` to avoid missing data.
- **Single-Use Tools**: Avoid reapplying tools already used in this order (e.g., `expand_period`); this voids the candidate and ends the order.
- **Verify Outputs**: Confirm `store_totals` is present in `available_outputs` before publishing to prevent invalid submissions.
- **Resource Limits**: Monitor `work_units` to avoid exceeding the allowed 7 units for tool applications.