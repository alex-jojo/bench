# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver `mapped_rows` by assigning reporting lines to original postings, preserving year-end adjustment entries

## Possible Strategies
Use preloaded account index and dictionary to map source postings directly to reporting lines via `map_lines` tool, ensuring `source_rows` are available through `expand_store`

## Retrieved Lessons
- From dependency-r05-r10: `load_dictionary` and `expand_store` are required to enable mapping, but `dictionary_attached` is already present in starting_stock
- From expansion-tool-selection-and-application-for-output-materialization: Direct mapping via `map_lines` is optimal when prerequisites are met

## Execution Checklist
1. Verify `source_rows` availability (inspect if missing)
2. If missing, apply `expand_store` to unlock `source_rows` (required prerequisite for `map_lines`)
3. Apply `map_lines` to generate `mapped_rows` using available `account_index` and `dictionary_attached` from starting_stock
4. Confirm `mapped_rows` exists in available_outputs
5. Publish when deliverable is complete

## Cautions
- Avoid redundant `expand_account` or `load_dictionary` calls as outputs are already in starting_stock
- Ensure `source_rows` is available before invoking `map_lines`
- Do not use `aggregate` as it produces irrelevant `store_totals` for this deliverable
- Monitor work units (max 3) and remaining calls (max 5) to avoid exhaustion

Current observations and environment feedback always override this skill.