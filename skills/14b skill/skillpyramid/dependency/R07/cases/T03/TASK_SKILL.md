# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-processing to deliver original postings with reporting lines assigned to each source account via mapped_rows output.

## Possible Strategies
Follow the sequence: expand account groups → attach dictionary → index accounts → map lines → publish. This aligns with dependency-r07-r08 (group expansion unlocks source rows), dependency-r07-r06 (dictionary and indexing prerequisites for mapping), and dependency-r07-r12 (dictionary attachment must precede indexing).

## Retrieved Lessons
- **dependency-r07-r08**: Expanding account and store groups is necessary to unlock source_rows, which is a prerequisite for mapping.
- **dependency-r07-r06**: Mapping requires both dictionary attachment (load_dictionary) and account indexing (index_accounts) to be completed first.
- **dependency-r07-r12**: The account dictionary must be attached before indexing accounts; otherwise, the operation voids the candidate.

## Execution Checklist
1. **Expand Account Groups**: Use `expand_account` and `expand_store` to generate `source_rows` (if not already present in starting_stock). This unlocks the original postings data required for mapping.
2. **Attach Dictionary**: Apply `load_dictionary` to attach the account dictionary to the workbook. This is a prerequisite for indexing (dependency-r07-r12).
3. **Index Accounts**: Run `index_accounts` to create `account_index`, linking source accounts to supplier keys. Requires `dictionary_attached` to be present.
4. **Map Lines**: Execute `map_lines` to assign reporting lines to each original posting. Requires both `account_index` and `source_rows` to be available.
5. **Verify Output**: Confirm `mapped_rows` is present in available_outputs. If missing, recheck prerequisites (source_rows, account_index).
6. **Publish**: Use `publish` to submit the worksheet once `mapped_rows` meets the deliverable requirements.

## Cautions
- Avoid redundant expansions (e.g., expanding period groups if not required for the deliverable).
- Never call `index_accounts` without first attaching the dictionary via `load_dictionary` (dependency-r07-r12).
- Monitor work_units and remaining_calls to ensure sufficient resources for all steps.
- If `source_rows` is missing after expansions, verify that `expand_account` and `expand_store` were executed successfully.
- Publication is only valid after `mapped_rows` is confirmed; premature publishing will fail.

Current observations and environment feedback always override this skill.