# Ledger Close: Source Posting Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the worksheet by expanding store and account groups, attaching the account dictionary, mapping lines to source_rows, and publishing when the worksheet meets the target deliverable of delivering one original posting per row with its period, store, source account, and signed amount.

## Possible Strategies
1. **Expand Grouping Structures**: Apply `expand_store` and `expand_account` to materialize required expanded groups.
2. **Attach Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.
4. **Publish**: Submit the worksheet for publication once all prerequisites are met.

## Retrieved Lessons
- **publication-workflow-preparation**: Expand account and store groups, attach dictionary, and validate required outputs before publication.
- **dependency-r01-r03**: `expand_account` directly produces `account_expanded`, which is sufficient for publication if the target is met.
- **dependency-r01-r07**: `load_dictionary`, `map_lines`, and `aggregate` are used to generate `store_totals` when store-level granularity is required.

## Execution Checklist
1. **Expand Store Group**: Call `expand_store` to materialize store_expanded.
2. **Expand Account Group**: Call `expand_account` to materialize account_expanded.
3. **Attach Dictionary**: Call `load_dictionary` to attach the account dictionary.
4. **Map Lines**: Call `map_lines` to assign reporting lines, generating `mapped_rows`.
5. **Verify Output Structure**: Ensure `mapped_rows` contains period, store, source account, and signed amount per row.
6. **Publish**: Call `publish` when the worksheet meets the target deliverable.

## Cautions
- Avoid reusing operations already performed (e.g., if `expand_store` or `expand_account` were previously applied).
- Ensure prerequisites exist before mapping (e.g., `dictionary_attached` must be present).
- Verify output structure matches target requirements (e.g., `mapped_rows` must include all required metadata).
- If `publish` is rejected, recheck the presence of required outputs (`account_expanded`, `dictionary_attached`, `mapped_rows`).
- Use the minimal number of calls and work units to complete the task efficiently.