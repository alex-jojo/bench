# Reporting-Line Assignment Flow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using pre-expanded store and period groups, leveraging account indexing and mapping tools to produce 'mapped_rows'.

## Possible Strategies
1. **Index Source Accounts**: Use `index_accounts` to build a batch index linking source accounts to supplier record keys.
2. **Map Postings**: Apply `map_lines` to assign reporting lines to original postings.
3. **Validate Output**: Confirm 'mapped_rows' is generated and meets deliverable criteria.
4. **Publish**: Submit the worksheet when 'mapped_rows' is complete.

## Retrieved Lessons
- **Deliverable Materialization Pattern**: Sequences `index_accounts` → `map_lines` → `publish` reliably produce 'mapped_rows' when starting stock includes `base_worksheet`, `period_expanded`, and `store_expanded`.
- **Grouped Process Flow**: Requires expanding groups (store, period, account), indexing, mapping, and publishing in sequence.
- **Dependency R10-R05**: Confirms `index_accounts` → `map_lines` → `publish` is optimal for "Reporting-line detail" with no irreversible failures.

## Execution Checklist
1. **Index Accounts**: Execute `index_accounts` to build the account index (prerequisite for `map_lines`).
2. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
3. **Verify Output**: Confirm 'mapped_rows' is produced and contains all source accounts.
4. **Publish**: Use `publish` to submit the worksheet when 'mapped_rows' meets deliverable criteria.

## Cautions
- Ensure `index_accounts` is completed before `map_lines` to avoid missing prerequisites.
- Verify source rows are available for mapping; if missing, the process will fail.
- Do not reuse previously applied operations (e.g., `aggregate` or `expand_account`) as they are irrelevant to this task.
- Publication is conditional on all required outputs (e.g., `mapped_rows`) being materialized.