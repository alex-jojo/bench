# Ledger Close: Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (`store_totals`) by expanding store groups, mapping reporting lines, and aggregating data, ensuring compliance with the target deliverable of "one signed total per period, store, and reporting line."

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize store-level grouping metadata if not already available.
2. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to original postings after store expansion.
3. **Aggregate Data**: Use `aggregate` to produce `store_totals` by grouping data per period and store.
4. **Validate and Publish**: Confirm `store_totals` is generated and submit the worksheet via `publish`.

## Retrieved Lessons
- **Group Hierarchy Initialization**: Expand store groups (`expand_store`) as a prerequisite for downstream tools like `map_lines` and `aggregate` (from `group-hierarchy-initialization`).
- **Prerequisite Checks**: Ensure `store_expanded` is available before applying `map_lines` or `aggregate` (from `dependency-r02-r03`).
- **Reporting Line Mapping**: `map_lines` requires `store_expanded` and `account_expanded` (from `dependency-r02-r10`).

## Execution Checklist
1. **Check Store Expansion**:  
   - Use `inspect` to verify `store_expanded` is present.  
   - If missing, apply `expand_store` (costs 1 call, 1 work unit).  

2. **Map Reporting Lines**:  
   - Apply `map_lines` to assign reporting lines (requires `store_expanded` and `account_expanded`).  

3. **Aggregate Data**:  
   - Use `aggregate` to generate `store_totals` (requires `mapped_rows` from `map_lines`).  

4. **Publish Deliverable**:  
   - Confirm `store_totals` is produced and call `publish` (costs 0 work units).  

5. **Verify Completion**:  
   - Use `inspect` to ensure all required outputs (`store_totals`, `mapped_rows`) are present before publishing.  

## Cautions
- **Single-Use Processing**: Do not reapply `expand_store` or `map_lines` after they’ve been used, as this voids the candidate.  
- **Work Unit Management**: Ensure sufficient work units (6 available) for `expand_store`, `map_lines`, and `aggregate`.  
- **Prerequisite Order**: Expand `store_expanded` before `map_lines` and `aggregate` to avoid missing prerequisites.  
- **Environment Feedback**: Prioritize steps based on `inspect` results, as the initial worksheet may already contain some expanded groups (e.g., `period_expanded`).  

Current observations and environment feedback always override this skill.