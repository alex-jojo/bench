# Deliver Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and publish `store_totals` by expanding the store group, mapping reporting lines to source data, and aggregating totals by period and store.

## Possible Strategies
1. **Verify Prerequisites**: Confirm `period_expanded` is available from starting stock and `store_expanded` is missing from `available_outputs`.
2. **Expand Store Group**: Use `expand_store` to unlock store-level data (ensuring it is the outermost remaining group).
3. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to source postings using `source_rows` (unlocked by store expansion).
4. **Aggregate Totals**: Use `aggregate` to produce `store_totals` grouped by period and store.
5. **Publish Output**: Submit `store_totals` for delivery once all prerequisites are satisfied.

## Retrieved Lessons
- **Expand-Group Pattern**: Use `expand_store` to unlock store-level data (from `expand-group` skill). This ensures the store group is the outermost remaining group to avoid voiding the candidate.
- **Mapping Dependency**: `map_lines` requires `source_rows`, which are unlocked by expanding the store group (as seen in `dependency-r08-r09`).
- **Aggregation Workflow**: `aggregate` produces `store_totals` from `mapped_rows` (as described in `dependency-r08-r20`).
- **Publication Timing**: `publish` is applied only when `store_totals` is available and resources (work units, calls) permit.

## Execution Checklist
- **Check Period Expansion**: Confirm `period_expanded` is present in `available_outputs` (from starting stock).  
- **Expand Store Group**:  
  - Use `expand_store` to produce `store_expanded`.  
  - Verify `store_expanded` appears in `available_outputs` after expansion.  
- **Map Reporting Lines**:  
  - Apply `map_lines` to generate `mapped_rows` using `source_rows` (unlocked by store expansion).  
  - Confirm `mapped_rows` is available before proceeding.  
- **Aggregate Totals**:  
  - Use `aggregate` to create `store_totals` from `mapped_rows`.  
  - Ensure `store_totals` is generated and no irreversible failures occur.  
- **Publish Output**:  
  - Apply `publish` to submit `store_totals` for delivery.  
  - Validate publication succeeds with remaining work units and calls.

## Cautions
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the store group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `store_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **Resource Limits**: Ensure sufficient work units (6 available) and calls (8 remaining) for all operations.  
- **No Redundancy**: This skill does not handle account or period expansion; it only orchestrates store expansion, mapping, and aggregation.  
- **Failure Mode**: If `source_rows` are missing after store expansion, inspect the worksheet to identify missing prerequisites.  

Current observations and environment feedback always override this skill.