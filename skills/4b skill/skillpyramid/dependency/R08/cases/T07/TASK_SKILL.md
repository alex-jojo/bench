# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the account dictionary and store expansion, ensuring the final output meets the target deliverable of `mapped_rows`.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to the workbook to enable mapping of source accounts to reporting lines.
2. **Index Accounts**: Use the `index_accounts` tool to generate an account index, leveraging the pre-existing `account_expanded` output from the supplier.
3. **Expand Store**: Apply `expand_store` to expose `source_rows`, which are required for the mapping step.
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings after dictionary attachment and store expansion.
5. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated and all prerequisites are met.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential tool application to materialize required outputs (dictionary, store expansion, mapping).
- **dependency-r08-r10**: Mandatory use of `expand_store` and `load_dictionary` before `map_lines`, with `account_expanded` already provided by the supplier.
- **dependency-r08-r05**: `load_dictionary` is required to enable `map_lines`, and `expand_store` is necessary to expose `source_rows`.

## Execution Checklist
1. **Load Dictionary**: Call `load_dictionary` to attach the account dictionary (required for mapping).
2. **Index Accounts**: Apply `index_accounts` to generate `account_index` using the pre-existing `account_expanded` output.
3. **Expand Store**: Execute `expand_store` to expose `source_rows` (required for mapping).
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings after dictionary and store expansion.
5. **Publish**: Confirm `mapped_rows` is generated and call `publish` to submit the worksheet.

## Cautions
- **Avoid Reapplying Expansions**: Do not reapply `expand_account` or `expand_period` if already performed by the supplier, as this voids the candidate.
- **Dictionary Dependency**: Ensure `load_dictionary` is called before `map_lines` to prevent mapping failures.
- **Store Expansion**: If `source_rows` are not available, `expand_store` must be used to generate them.
- **Single-Use Processing**: Reapplying any tool (e.g., `index_accounts`) voids the candidate and ends the order.
- **Publication Check**: Only publish when `mapped_rows` is explicitly generated and all required outputs are present.

Current observations and environment feedback always override this skill.