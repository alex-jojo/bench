# Map Lines for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required output `mapped_rows` for the "Reporting-line detail" task.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize the account hierarchy.
2. **Index Accounts**: Apply `index_accounts` to build a batch index linking source accounts to supplier record keys.
3. **Expand Period Group**: Use `expand_period` to enable period-specific mapping.
4. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts after ensuring the dictionary is attached.
5. **Publish**: Submit the worksheet when `mapped_rows` is produced.

## Retrieved Lessons
- **Workflow-Driven Preparation**: Follow the sequence `expand_account → index_accounts → expand_period → map_lines` to generate `mapped_rows` (dependency-r03-r10).
- **Dictionary Attachment**: If `dictionary_attached` is already present in the starting stock, no need to call `load_dictionary` explicitly (dependency-r03-r10).
- **Publication Criteria**: Ensure `mapped_rows` is present and the worksheet meets the deliverable schema before calling `publish` (dependency-r03-r05).

## Execution Checklist
1. **Check Prerequisites**: Confirm `base_worksheet` and `store_expanded` are available (starting stock).
2. **Expand Account**: Call `expand_account` to generate `account_expanded`.
3. **Index Accounts**: Apply `index_accounts` to create the account index.
4. **Expand Period**: Use `expand_period` to materialize the period key.
5. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts.
6. **Verify Output**: Ensure `mapped_rows` is produced and all required outputs are present.
7. **Publish**: Call `publish` when the worksheet meets the deliverable criteria.

## Cautions
- **Order Sensitivity**: Tools must be applied in the sequence `expand_account → index_accounts → expand_period → map_lines`. Reversing or skipping steps voids the candidate.
- **Dictionary Dependency**: If `dictionary_attached` is not present, `map_lines` will fail. Ensure it is preloaded or explicitly attached.
- **Single-Use Processing**: Once a tool is applied (e.g., `expand_account`), it cannot be reapplied. Missing prerequisites (e.g., `account_expanded`) void the candidate.
- **Minimal Calls**: Avoid redundant steps (e.g., `aggregate`) unless explicitly required by the task.

Current observations and environment feedback always override this skill.