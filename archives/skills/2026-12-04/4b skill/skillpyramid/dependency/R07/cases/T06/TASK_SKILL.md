# Ledger Close Output Materialization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a data processing workflow to generate store_totals by expanding groups, mapping lines, indexing accounts, and aggregating totals, while respecting resource limits and output dependencies.

## Possible Strategies
1. **Expand Required Groups**: Use `expand_store` and `expand_account` to materialize store and account groups.
2. **Index Accounts**: Apply `index_accounts` to link source accounts to supplier records.
3. **Map Reporting Lines**: Use `map_lines` to assign reporting lines using the attached dictionary.
4. **Aggregate Totals**: Apply `aggregate` to produce store_totals after ensuring all prerequisites are met.
5. **Publish**: Submit the worksheet once all required outputs are generated.

## Retrieved Lessons
- **tool-driven-output-materialization-and-publication-workflow**: Follow sequential tool application to materialize outputs and ensure publication compliance.
- **dependency-r07-r10**: Expand account and store groups before mapping lines, and use `index_accounts` to enable accurate mapping.
- **dependency-r07-r02**: `account_expanded` is mandatory for publication, so `expand_account` must be applied.

## Execution Checklist
1. **Check for store_expanded**: If missing, execute `expand_store`.
2. **Check for account_expanded**: If missing, execute `expand_account`.
3. **Check for account_index**: If missing, execute `index_accounts`.
4. **Check for mapped_rows**: If missing, execute `map_lines`.
5. **Aggregate totals**: Apply `aggregate` to produce `store_totals`.
6. **Publish**: Use `publish` to submit the worksheet once all prerequisites are satisfied.

## Cautions
- Avoid reapplying already performed operations (e.g., `expand_period` if already expanded).
- Ensure prerequisite outputs (e.g., `account_expanded`, `store_expanded`) exist before proceeding.
- Monitor work unit consumption to avoid exceeding resource limits.
- If `dictionary_attached` is not present, explicitly call `load_dictionary` before `map_lines`.
- Verify that `store_totals` is the only required output to prevent unnecessary processing.