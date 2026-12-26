# Aggregate Store Totals with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by ensuring prerequisite mappings are complete, then aggregating using period/store/reporting line keys while respecting single-use operation constraints.

## Possible Strategies
1. Verify account_index exists or create it using index_accounts
2. Expand period groups to unlock source_rows
3. Map source_rows to reporting lines
4. Aggregate using store/period/reporting line keys
5. Publish when store_totals is complete

## Retrieved Lessons
- **dependency-r11-r07** confirms the sequence: index_accounts → map_lines → aggregate for store totals
- **dependency-r11-r05** shows expanding period is required to access source_rows for mapping
- **dependency-r11-r18** establishes account_index is a prerequisite for period expansion

## Execution Checklist
1. Check if `dictionary_attached` exists in available outputs
   - If missing, apply `load_dictionary` to attach account dictionary
2. Verify `account_index` is present
   - If missing, apply `index_accounts` to generate account index
3. Apply `expand_period` to unlock `source_rows` (required for mapping)
4. Apply `map_lines` to generate `mapped_rows` with reporting line assignments
5. Apply `aggregate` using store/period/reporting line keys to produce `store_totals`
6. Confirm `store_totals` matches deliverable requirements
7. Call `publish` to submit the completed worksheet

## Cautions
- Single-use operations may void candidate if reused
- Work unit budget (6 units) limits complex operations
- Must avoid redundant expansions of already-opened groups
- Ensure `dictionary_attached` is present before generating `account_index`
- Verify `source_rows` availability after `expand_period` before mapping

Current observations and environment feedback always override this skill.