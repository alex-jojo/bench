# Year-End Adjustment Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data mapping with batch preservation constraints to deliver `mapped_rows` containing reporting lines for original postings.

## Possible Strategies
Follow sequential expansion and mapping pattern:
1. Expand store groups to unlock nested data
2. Index accounts using pre-attached dictionary
3. Expand account groups to expose source rows
4. Map lines to assign reporting lines
5. Validate output completeness before publication

## Retrieved Lessons
- Sequential processing requires expanding groups before indexing (hierarchical-data-processing-workflow)
- Store expansion precedes account expansion in successful trajectories (dependency-r02-r10)
- Mapping requires both dictionary attachment and account index (dependency-r02-r06)
- Period/store expansions may be pre-attached in starting stock (dependency-r02-r05)

## Execution Checklist
1. Confirm `dictionary_attached` and `period_expanded` are present in starting_stock
2. Execute `expand_store` if `store_expanded` is missing (required for account indexing)
3. Apply `index_accounts` to link source accounts to supplier records
4. Execute `expand_account` to expose `source_rows` (prerequisite for mapping)
5. Run `map_lines` to assign reporting lines to original postings
6. Verify `mapped_rows` appears in available_outputs
7. Use `publish` when deliverable is complete and work units remain

## Cautions
- Never reapply single-use operations like `expand_store` after output exists
- Ensure work units ≥ 3 (required for expansion + mapping + publish)
- Maintain batch separation during mapping to preserve year-end adjustments
- Verify `source_rows` availability before mapping (may require account expansion)
- Publication fails if any prerequisite step is skipped or reordered

Current observations and environment feedback always override this skill.