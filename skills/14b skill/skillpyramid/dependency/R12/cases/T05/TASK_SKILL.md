# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data mapping to deliver original postings with reporting lines assigned to each source account, producing `mapped_rows` as the required output.

## Possible Strategies
Follow the validated sequence from dependency-r12-r06: index_accounts → load_dictionary → map_lines, while verifying source_rows availability and avoiding redundant expansions. If source_rows are missing, expand necessary groups to generate them before mapping.

## Retrieved Lessons
- **dependency-r12-r06**: Confirmed that `index_accounts` → `load_dictionary` → `map_lines` is the minimal sequence to generate `mapped_rows`, assuming `source_rows` and `account_expanded` are available.
- **structured-data-processing-workflow**: Emphasizes prerequisite validation and modular tool sequencing to avoid voiding operations.
- **data-processing-workflow**: Highlights the importance of verifying required outputs and applying tools in logical sequence (expansions first, then mappings).

## Execution Checklist
1. **Verify source_rows availability**: Check `available_outputs` for `source_rows`. If missing, expand `store` and `period` groups using `expand_store` and `expand_period` to generate them (as `account_expanded` is already in starting_stock).
2. **Build account index**: Apply `index_accounts` to create `account_index` if it is missing from `available_outputs`.
3. **Attach dictionary**: Use `load_dictionary` to produce `dictionary_attached` if it is not already present.
4. **Map lines**: Execute `map_lines` to assign reporting lines, generating `mapped_rows` as the required output.
5. **Publish**: Confirm `mapped_rows` is in `available_outputs` and use `publish` to submit the worksheet.

## Cautions
- Avoid redundant expansions: `account_expanded` is already in starting_stock, so no need to re-expand it.
- Ensure `source_rows` are present before `map_lines`: Failing to generate them will void the operation.
- Monitor work_units: Each step consumes one work unit; ensure at least 3 units remain before executing the full sequence.
- Do not skip `index_accounts` or `load_dictionary`: These are prerequisites for `map_lines` in this task configuration.

Current observations and environment feedback always override this skill.