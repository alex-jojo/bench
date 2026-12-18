# Reporting-Line Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line by expanding required groups, loading dictionaries, mapping lines, and aggregating results.

## Possible Strategies
1. Expand store group to unlock store-level keys
2. Load account dictionary for mapping
3. Map lines to assign reporting lines to source data
4. Aggregate store totals with period/store dimensions
5. Publish final store_totals output

## Retrieved Lessons
- **Group Expansion**: Expand store group first to unlock store-level keys (dependency-r08-r07)
- **Dictionary Loading**: Required before mapping lines (dependency-r08-r17)
- **Mapping Workflow**: Requires account_index and dictionary_attached (dependency-r08-r06)
- **Aggregation**: Must occur after mapping and dictionary loading (dependency-r08-r07)

## Execution Checklist
1. **Expand Store Group**: 
   - Action: `expand_store` → Produces `store_expanded`
   - Verify: `store_expanded` appears in `available_outputs`

2. **Load Dictionary**: 
   - Action: `load_dictionary` → Produces `dictionary_attached`
   - Verify: `dictionary_attached` is available

3. **Map Lines**: 
   - Action: `map_lines` → Produces `mapped_rows`
   - Verify: `mapped_rows` appears in `available_outputs`

4. **Aggregate Totals**: 
   - Action: `aggregate` → Produces `store_totals`
   - Verify: `store_totals` is available and unvoided

5. **Publish Output**: 
   - Action: `publish` → Submits `store_totals` as deliverable
   - Verify: `store_totals` meets target requirements

## Cautions
- **Prerequisite Order**: Store expansion must precede dictionary loading and mapping
- **Single-use**: Reapplying expansions voids the candidate
- **Work Units**: 7 units remain for processing (1 for each expand/load/map/aggregate)
- **Call Limits**: 9 calls available (use 5 for core operations + 4 for verification)

Current observations and environment feedback always override this skill.