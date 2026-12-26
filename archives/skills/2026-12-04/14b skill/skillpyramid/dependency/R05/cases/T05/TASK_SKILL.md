# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver original postings with reporting lines assigned (`mapped_rows`)

## Possible Strategies
Follow the validated sequence from dependency-r05-r10: load_dictionary → expand_store → map_lines → publish. Leverage existing `account_expanded` from starting_stock to avoid redundant expansions.

## Retrieved Lessons
- dependency-r05-r10 confirms `load_dictionary` must precede mapping operations
- dependency-r05-r05 validates `expand_store` unlocks `source_rows` required for `map_lines`
- expansion-tool-selection-for-output-materialization establishes tool-to-output mapping logic

## Execution Checklist
1. Verify `dictionary_attached` exists (inspect if needed)
   - If missing, apply `load_dictionary` (costs 1 call, 1 work unit)
2. Confirm `source_rows` availability
   - If missing, apply `expand_store` (costs 1 call, 1 work unit)
3. Apply `map_lines` to generate `mapped_rows` (costs 1 call, 1 work unit)
4. Validate `mapped_rows` appears in available_outputs
5. Execute `publish` to complete the order (costs 1 call, 0 work units)

## Cautions
- Avoid redundant `expand_account` calls (already in starting_stock)
- Monitor work_units (max 5) and remaining_calls (max 7) during operations
- If `source_rows` is missing after `expand_store`, inspect worksheet state
- Do not apply `aggregate` unless `store_totals` is explicitly required

Current observations and environment feedback always override this skill.