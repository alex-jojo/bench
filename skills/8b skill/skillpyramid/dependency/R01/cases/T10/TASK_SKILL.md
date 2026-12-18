# Ledger Close Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding required groups, mapping lines, and aggregating data to meet deliverable requirements.

## Possible Strategies
1. Expand account, period, and store groups sequentially using `expand_account`, `expand_period`, and `expand_store`.
2. Map source data to reporting lines using `map_lines` after group expansions.
3. Aggregate mapped data into `store_totals` using `aggregate`.
4. Publish the final worksheet with `publish`.

## Retrieved Lessons
- **Group Expansion Order**: Expand account, period, and store groups before mapping (from `expand-group` and `dependency-r01-r17`).
- **Dictionary Prerequisite**: `dictionary_attached` is already in starting_stock, so no need to reload (from `dependency-r01-r04`).
- **Single-Use Processing**: Each tool (e.g., `expand_*`, `map_lines`, `aggregate`) is single-use and irreversible (from `dependency-r01-r07`).

## Execution Checklist
1. **Expand Account Group**  
   - Use `expand_account` to generate `account_expanded`.  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.

2. **Expand Period Group**  
   - Use `expand_period` to generate `period_expanded`.  
   - Confirm `period_expanded` is in `available_outputs` with `inspect`.

3. **Expand Store Group**  
   - Use `expand_store` to generate `store_expanded`.  
   - Ensure `store_expanded` is available via `inspect`.

4. **Map Lines**  
   - Apply `map_lines` to assign reporting lines to postings.  
   - Validate `mapped_rows` appears in `available_outputs` after mapping.

5. **Aggregate Totals**  
   - Use `aggregate` to produce `store_totals` grouped by period, store, and reporting line.  
   - Confirm `store_totals` is in `available_outputs` via `inspect`.

6. **Publish**  
   - Submit worksheet with `publish` when `store_totals` meets deliverable requirements.

## Cautions
- **Group Expansion Order**: Expanding groups out of order may void candidates. Always expand account, period, and store sequentially.  
- **Resource Limits**: Use 5 work units (3 for expansions, 1 for mapping, 1 for aggregation) and 6 calls (7 remaining).  
- **Single-Use Tools**: Reapplying `expand_*` on already expanded groups voids the candidate.  
- **Prerequisites**: Ensure `mapped_rows` is available before aggregation.  
- **No Redundancy**: `load_dictionary` is already in starting_stock; do not reload.  

Current observations and environment feedback always override this skill.