# Deliver Store Totals with Signed Period/Store/Reporting Line Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` with signed totals per period, store, and reporting line while preserving year-end adjustment entries. Requires expanding groups, mapping source rows, and aggregation.

## Possible Strategies
1. Load account dictionary to enable mapping
2. Index accounts using source_rows to create account_index
3. Map source_rows to reporting lines using map_lines
4. Aggregate mapped data into store_totals by period/store
5. Publish final totals ensuring year-end adjustments remain intact

## Retrieved Lessons
- **Dependency-r08-r07**: Expand store group before mapping (even if already expanded, verify availability)
- **Dependency-r08-r20**: Group expansion → mapping → aggregation workflow
- **Expand-group**: Outermost group expansion pattern with prerequisite checks

## Execution Checklist
1. **Confirm store_expanded availability** (already in starting_stock)
2. **Load dictionary** (missing from initially_missing_outputs)
3. **Index accounts** using source_rows (required for mapping)
4. **Map lines** to create mapped_rows (missing from initially_missing_outputs)
5. **Aggregate** mapped_rows to produce store_totals (required output)
6. **Publish** when all prerequisites are met and adjustments preserved

## Cautions
- **Adjustment Preservation**: Ensure mapping doesn't alter year-end adjustment entries
- **Resource Limits**: 4 work units available for aggregation and publication
- **Prerequisite Order**: Dictionary must be loaded before account indexing
- **Group Validity**: Verify store is outermost group before expansion (already confirmed in starting_stock)

Current observations and environment feedback always override this skill.