# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings using available account and period expansions.

## Possible Strategies
1. Expand store groups to generate source_rows if missing
2. Attach account dictionary for mapping
3. Apply map_lines to assign reporting lines
4. Publish when mapped_rows is available

## Retrieved Lessons
- From group-expansion-key-materialization: Expanding worksheet groups is required to unlock source data when not present in starting stock
- From dependency-r05-r08: Store expansion is critical for source_rows generation
- From dependency-r05-r10: Dictionary attachment is prerequisite for successful mapping

## Execution Checklist
1. [Check] Confirm `source_rows` availability through inspection
2. [If missing] Apply `expand_store` to generate `store_expanded` and unlock `source_rows`
3. Apply `load_dictionary` to attach account mapping data
4. Apply `map_lines` to assign reporting lines to postings
5. [Verify] Confirm `mapped_rows` appears in available_outputs
6. Execute `publish` when deliverable requirements are met

## Cautions
- Avoid redundant group expansions that consume work units without benefit
- Ensure work_units (currently 4) are sufficient for required operations
- Verify `source_rows` availability before applying mapping operations
- Do not apply `aggregate` unless store_totals is explicitly required

Current observations and environment feedback always override this skill.