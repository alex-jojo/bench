# Generate Store Totals with Group Expansion and Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` by expanding required groups (period, store, account), mapping source postings to reporting lines, and aggregating data for the requested grouping keys.

## Possible Strategies
1. **Load Dictionary First**: Attach the account dictionary (`load_dictionary`) to enable mapping operations.
2. **Sequential Group Expansion**: Expand account (`expand_account`), store (`expand_store`), and period (`expand_period`) groups to expose source data.
3. **Map Lines**: Use `map_lines` to assign reporting lines to postings after ensuring `account_index` and `source_rows` are available.
4. **Aggregate Totals**: Apply `aggregate` to compute totals using mapped data.
5. **Publish Final Output**: Submit `store_totals` once all grouping and mapping operations are complete.

## Retrieved Lessons
- **Dictionary Attachment Requirement**: `load_dictionary` is mandatory before `map_lines` (from dependency-r01-r05).
- **Group Expansion Order**: Account and store groups must be expanded before mapping (from dependency-r01-r07 and dependency-r01-r18).
- **Single-Use Processing**: Avoid redundant expansions or operations to prevent voiding the candidate (from expand-group).
- **Prerequisite Validation**: Confirm `account_index` (starting_stock) and expanded groups are available before mapping.

## Execution Checklist
- **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.  
- **Expand Account Group**: Use `expand_account` to expose the account group (required for `map_lines`).  
- **Expand Store Group**: Use `expand_store` to expose the store group (required for period/store grouping).  
- **Verify Source Rows**: Inspect `available_outputs` to confirm `source_rows` are accessible after expansions.  
- **Map Lines**: Run `map_lines` to assign reporting lines to postings using `account_index` (from starting_stock).  
- **Aggregate Totals**: Apply `aggregate` to compute totals using `mapped_rows` as input.  
- **Publish**: Submit `store_totals` via `publish` when it appears in `available_outputs`.

## Cautions
- **No Redundant Expansions**: Reapplying `expand_*` on already expanded groups voids the candidate.  
- **Prerequisite Checks**: Ensure `load_dictionary` completes before expansion and mapping.  
- **Resource Limits**: Monitor remaining calls (9) and work units (7) to avoid exceeding limits.  
- **Order Sensitivity**: Expand groups (account/store/period) before mapping; failure to do so causes publication rejection.  

Current observations and environment feedback always override this skill.