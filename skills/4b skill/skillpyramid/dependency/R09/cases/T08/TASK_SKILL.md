# Ledger Close: Period-Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform ledger close processing to generate signed totals per period, store, and reporting line, ensuring year-end adjustment batch entries remain unmerged.

## Possible Strategies
1. **Expand Account Group**: Ensure `account_expanded` is available for publication (required by the task).
2. **Index Accounts**: Generate `account_index` to link source accounts to supplier records.
3. **Load Dictionary**: Attach the account dictionary to enable mapping.
4. **Map Lines**: Assign reporting lines to source rows.
5. **Aggregate Totals**: Generate `store_totals` by grouping on period, store, and reporting line.
6. **Publish Results**: Submit the finalized worksheet when `store_totals` meets the deliverable criteria.

## Retrieved Lessons
- **dependency-r09-r06**: Mapping lines (`map_lines`) directly produces `mapped_rows` after prerequisite setup.
- **dependency-r09-r18**: `account_expanded` is mandatory for publication; missing it voids the candidate.
- **dependency-r09-r07**: `load_dictionary → map_lines → aggregate → publish` sequence validates `store_totals`.

## Execution Checklist
1. **Verify Account Index**: If `account_index` is missing, call `index_accounts` to generate it.
2. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary.
3. **Map Lines**: Execute `map_lines` to assign reporting lines to source rows.
4. **Aggregate Totals**: Use `aggregate` with grouping keys `period`, `store`, and `reporting_line` to preserve adjustment entries.
5. **Publish**: Call `publish` only when `store_totals` is available and meets the deliverable criteria.

## Cautions
- **Avoid Reapplication**: Do not reapply completed operations (e.g., `expand_account` if already expanded).
- **Grouping Precision**: Ensure `aggregate` uses exact keys (`period`, `store`, `reporting_line`) to prevent merging adjustment batches.
- **Work Unit Management**: Monitor remaining work units (4 available) to avoid exceeding limits.
- **Publication Validity**: Only publish when all required outputs (`store_totals`) are present and the worksheet meets the task’s criteria.