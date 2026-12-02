# Ledger Close: Store Totals Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate signed totals per period, store, and reporting line while preserving year-end adjustment entries as separate, unmerged entries.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to link source rows to reporting lines.
2. **Map Lines**: Assign reporting lines to source rows using the dictionary.
3. **Aggregate**: Generate `store_totals` by grouping on period, store, and reporting line.
4. **Publish**: Submit the worksheet once totals meet the deliverable criteria.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential tool application (load_dictionary → map_lines → aggregate → publish) ensures minimal calls and compliance with single-use rules.
- **dependency-r08-r07**: Mandatory use of `load_dictionary`, `map_lines`, and `aggregate` to produce `store_totals` with signed totals per grouping.
- **dependency-r08-r10**: Reporting-line assignment requires `load_dictionary` and `expand_store` (already expanded in starting_stock) to expose `source_rows`.

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary (required for mapping).
2. **Map Lines**: Use `map_lines` to assign reporting lines to source rows (requires `dictionary_attached` from Step 1).
3. **Aggregate**: Apply `aggregate` with grouping keys (period, store, reporting line) to generate `store_totals`.
4. **Publish**: Submit the worksheet via `publish` when `store_totals` is finalized and all year-end adjustments are preserved as separate entries.

## Cautions
- **Single-use Processing**: Do not reapply `load_dictionary`, `map_lines`, or `aggregate` once executed; this voids the candidate and ends the order.
- **Preserve Adjustments**: Ensure year-end adjustment entries remain unmerged during aggregation by not applying grouping rules to them.
- **Check Prerequisites**: Confirm `dictionary_attached` and `source_rows` are available before mapping. If `expand_store` is already expanded (from starting_stock), it is redundant.
- **Work Unit Constraints**: Use only 4 work units (aggregate = 1, load_dictionary = 1, map_lines = 1, publish = 0). Remaining calls (6) are for verification or fallback steps.