# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data mapping to produce `mapped_rows` by assigning reporting lines to source accounts

## Possible Strategies
1. Verify prerequisites: `source_rows` (via `expand_account`), `dictionary_attached` (via `load_dictionary`), and `account_index` (via `index_accounts`)
2. Execute `map_lines` only after all dependencies are satisfied
3. Confirm `mapped_rows` output matches deliverable format before publishing

## Retrieved Lessons
- From *Mapping Lines for Reporting-Line Detail* (dependency-r02-r06): `map_lines` requires `dictionary_attached` and `account_index` to be completed first
- From *Hierarchical Data Processing Workflow*: Sequential processing of expansions and indexing is critical for mapping success
- From *Reporting Line Assignment Workflow* (dependency-r02-r10): Store expansion precedes account expansion in successful trajectories

## Execution Checklist
1. **Check prerequisites** using `inspect`:
   - Confirm `source_rows` availability (may require `expand_account`)
   - Verify presence of `dictionary_attached` (load if missing via `load_dictionary`)
   - Ensure `account_index` exists (generate via `index_accounts` if missing)

2. **Execute mapping**:
   - Apply `map_lines` only if all prerequisites are satisfied
   - Confirm output `mapped_rows` appears in available_outputs

3. **Final validation**:
   - Verify `mapped_rows` matches deliverable format requirements
   - Use `publish` to submit worksheet when target output is complete

## Cautions
- Never reapply single-use operations like `expand_account` or `map_lines` after their outputs exist (voids candidate)
- Aggregation (`aggregate`) is unnecessary for this deliverable
- Monitor work unit consumption - mapping operations cost 1 work unit
- If `source_rows` is missing, expand account groups before mapping
- Publication fails if `mapped_rows` is not explicitly present in available_outputs

Current observations and environment feedback always override this skill.