# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period, store, and reporting line by applying the necessary processing tools in sequence.

## Possible Strategies
1. Expand store and period groups to unlock grouping structure.
2. Map reporting lines to original postings.
3. Aggregate totals for the required grouping keys.
4. Publish when the worksheet meets the deliverable criteria.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence to generate required outputs (store_expanded, mapped_rows, store_totals).
- **dependency-r03-r01**: Expanding store is necessary to materialize store_expanded, which is required for publication.
- **dependency-r03-r08**: Expanding store, account, and period groups is necessary to derive structured outputs before publication.

## Execution Checklist
1. **Check if store_expanded is missing**: If yes, apply `expand_store` to generate it.
2. **Check if period_expanded is missing**: If yes, apply `expand_period` to generate it.
3. **Apply map_lines**: Assign reporting lines using store_expanded and period_expanded.
4. **Apply aggregate**: Produce store_totals using mapped_rows.
5. **Publish**: Submit the worksheet when store_totals is present and all prerequisites are met.

## Cautions
- Avoid reusing already applied operations (single-use rule).
- Ensure prerequisites (e.g., store_expanded) are met before aggregation.
- Monitor work units and release candidates to avoid exceeding limits.
- If `inspect` reveals missing outputs (e.g., source_rows), reevaluate the workflow.
- Publication is only allowed when all required outputs (store_totals) are present.