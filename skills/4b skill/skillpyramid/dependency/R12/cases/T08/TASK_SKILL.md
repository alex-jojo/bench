# Ledger Close: Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` with signed totals per period, store, and reporting line while preserving year-end adjustment entries as separate lines.

## Possible Strategies
1. **Establish Mapping Context**: Use `load_dictionary` to attach the account dictionary, then `index_accounts` to build the account index.
2. **Assign Reporting Lines**: Apply `map_lines` to assign reporting lines to source accounts.
3. **Aggregate Totals**: Use `aggregate` to generate totals by period/store/reporting line, ensuring year-end adjustments remain as separate entries.
4. **Publish Results**: Submit the worksheet once `store_totals` meets the deliverable criteria.

## Retrieved Lessons
- **Grouped Tool Application**: Sequentially apply `load_dictionary`, `index_accounts`, `map_lines`, and `aggregate` to resolve mapping and grouping constraints.
- **Structured Tool Sequence**: Ensure `load_dictionary` precedes `map_lines`, and `aggregate` is applied after `mapped_rows` is generated.
- **Dependency-R12-R07**: Confirm `load_dictionary` is required for `map_lines`, and `aggregate` produces `store_totals` when valid grouping keys (store, period) are available.

## Execution Checklist
1. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (required for `map_lines`).
2. **Index Accounts**: Run `index_accounts` to build the account index (required for mapping).
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts.
4. **Aggregate Totals**: Use `aggregate` to generate `store_totals` by period/store/reporting line.
5. **Publish**: Submit the worksheet via `publish` once `store_totals` is validated.

## Cautions
- **Preserve Adjustments**: Ensure year-end adjustment entries remain as separate lines during aggregation.
- **No Reapplication**: Avoid applying operations to already processed outputs (e.g., `aggregate` after `store_totals` is generated).
- **Prerequisite Order**: `load_dictionary` must precede `map_lines`; `aggregate` requires `mapped_rows` and valid grouping keys.
- **Work Unit Efficiency**: Use minimal calls (4 work units) to avoid unnecessary steps.