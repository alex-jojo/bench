# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and reporting line by expanding required groups, mapping lines, and aggregating data using available tools and starting stock.

## Possible Strategies
1. Expand period and store groups to unlock source data (using `expand_period` and `expand_store`)
2. Map reporting lines using existing `account_index` from starting_stock
3. Aggregate mapped data into `store_totals` using `aggregate`
4. Publish final deliverable when requirements are met

## Retrieved Lessons
- Use `expand-group-output` pattern for group expansion (account, store, period)
- Follow `expand_period → map_lines → aggregate` sequence from dependency-r11-r05
- Reuse `expand-group-output` for store expansion as in dependency-r11-r07

## Execution Checklist
- **Expand Period Group**: Execute `expand_period` to produce `period_expanded` (required for mapping)
- **Expand Store Group**: Execute `expand_store` to produce `store_expanded` (required for aggregation)
- **Map Lines**: Execute `map_lines` to assign reporting lines using existing `account_index` from starting_stock
- **Verify Mapped Rows**: Confirm `mapped_rows` appears in `available_outputs` before aggregation
- **Aggregate Totals**: Execute `aggregate` to produce `store_totals` grouped by period and store
- **Publish Worksheet**: Execute `publish` to submit the completed worksheet with `store_totals`

## Cautions
- Ensure period and store expansions are performed only once (already in initially_missing_outputs)
- Verify `mapped_rows` exists before calling `aggregate` (missing in initially_missing_outputs)
- Monitor remaining calls (7) and work units (5) to avoid exceeding limits
- Do not perform redundant expansions if groups are already present in `available_outputs`

Current observations and environment feedback always override this skill.