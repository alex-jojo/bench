# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical worksheet processing to deliver `mapped_rows` by assigning reporting lines to original postings through structured expansion and mapping.

## Possible Strategies
1. Expand store/period groups to reveal source rows if missing
2. Index accounts to link source accounts to supplier records
3. Map lines to assign reporting lines to postings
4. Publish when deliverable requirements are met

## Retrieved Lessons
- "hierarchical-worksheet-processing" provides structural guidance for worksheet operations
- "structured-hierarchical-data-processing" outlines expansion and mapping sequences
- "dependency-r06-r05" confirms index-then-map workflow patterns
- "dependency-r06-r08" validates expansion strategies for revealing source data

## Execution Checklist
1. **Verify prerequisites**: Check if `source_rows` and `account_index` are available in `available_outputs`
2. **Expand store group**: If `source_rows` is missing, apply `expand_store` to unlock them (costs 1 work unit)
3. **Index accounts**: If `account_index` is missing, apply `index_accounts` (costs 1 work unit)
4. **Map lines**: Execute `map_lines` to assign reporting lines to postings (costs 1 work unit)
5. **Validate output**: Confirm `mapped_rows` is present and matches deliverable format
6. **Publish**: Submit worksheet using `publish` when all requirements are met

## Cautions
- Avoid redundant expansions (e.g., re-expanding already-opened groups)
- Ensure work units (5 available) are sufficient for required operations
- Verify output format matches deliverable requirements before publication
- If `dictionary_attached` is required for `index_accounts`, ensure it is available through `load_dictionary` first

Current observations and environment feedback always override this skill.