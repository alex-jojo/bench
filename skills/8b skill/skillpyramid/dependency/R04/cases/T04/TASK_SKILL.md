# Ledger Close Workflow for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` output by expanding necessary groups, attaching the account dictionary, mapping source rows to reporting lines, and aggregating totals per period, store, and reporting line.

## Possible Strategies
1. Expand required groups (`store`, `period`) to unlock data for mapping.
2. Attach the account dictionary to enable line mapping.
3. Map source rows to reporting lines using expanded groups and dictionary.
4. Aggregate mapped data into `store_totals` grouped by period, store, and reporting line.

## Retrieved Lessons
- **Expand Store First**: Use `expand_store` to generate `store_expanded` (required for store-level grouping).  
- **Period Expansion**: Explicitly expand `period` group to ensure period-level grouping in aggregation.  
- **Dictionary Attachment**: Load dictionary before mapping to enable line assignment.  
- **Ordered Mapping**: Map lines after all expansions and dictionary attachment to ensure complete data context.  
- **Aggregate Totals**: Use `aggregate` to produce `store_totals` once mapped data is available.

## Execution Checklist
1. **Verify Base Worksheet**: Confirm `base_worksheet` is in `starting_stock`.  
2. **Expand Period Group**: Execute `expand_period` to produce `period_expanded` (required for period grouping).  
3. **Expand Store Group**: Execute `expand_store` to produce `store_expanded` (required for store grouping).  
4. **Load Dictionary**: Run `load_dictionary` to attach the account dictionary.  
5. **Map Lines**: Apply `map_lines` to assign reporting lines to postings using expanded groups and dictionary.  
6. **Aggregate Totals**: Execute `aggregate` to generate `store_totals` grouped by period, store, and reporting line.  
7. **Publish**: Use `publish` to submit `store_totals` if it matches the deliverable criteria.  

## Cautions
- **Single-Use Processing**: Reapplying any tool voids the candidate.  
- **Resource Limits**: 7 work units and 9 calls remain; optimize steps to avoid exceeding limits.  
- **Prerequisite Order**: Period and store expansions must precede mapping and aggregation.  
- **Exact Output**: Publication requires `store_totals` as the sole output; avoid incomplete or extra outputs.  
- **No Extra Commands**: Only use tools in `action_space` (e.g., `expand_period`, `expand_store`, `load_dictionary`, `map_lines`, `aggregate`, `publish`).  

Current observations and environment feedback always override this skill.