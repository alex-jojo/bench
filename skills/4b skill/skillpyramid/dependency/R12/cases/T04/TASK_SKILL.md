# Ledger Close: Period-Store Totals with Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial worksheet processing to generate period-specific store totals with reporting line differentiation, ensuring compliance with deliverable criteria.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to establish mapping relationships.
2. **Expand Period and Store Groups**: Unlock grouping keys required for aggregation.
3. **Map Reporting Lines**: Assign lines to original postings using the dictionary.
4. **Aggregate Totals**: Generate store_totals by grouping on period, store, and reporting line.
5. **Publish Results**: Submit the worksheet when deliverable criteria are met.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential tool application (load_dictionary → expand_period → expand_store → map_lines → aggregate → publish) ensures required outputs are generated.
- **dependency-r12-r03**: Expanding period and store groups is critical for period-specific totals.
- **dependency-r12-r08**: Group expansions resolve metadata requirements for publication.

## Execution Checklist
1. **Check Available Outputs**: Confirm `dictionary_attached` is present (load_dictionary required).
2. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (required for aggregation).
3. **Expand Store Group**: Use `expand_store` to generate `store_expanded` (required for aggregation).
4. **Map Reporting Lines**: Apply `map_lines` to produce `mapped_rows` (required for aggregation).
5. **Aggregate Totals**: Execute `aggregate` to generate `store_totals` (required output).
6. **Publish Results**: Use `publish` when `store_totals` is present and deliverable criteria are met.

## Cautions
- Ensure `expand_period` and `expand_store` are applied before aggregation to unlock grouping keys.
- Avoid redundant operations (e.g., reapplying `expand_period` after it has been used).
- Monitor work unit consumption to avoid exceeding limits.
- If `dictionary_attached` is missing, load it first before mapping or aggregation.
- Publication is only valid when `store_totals` meets the required period/store/reporting line specificity.