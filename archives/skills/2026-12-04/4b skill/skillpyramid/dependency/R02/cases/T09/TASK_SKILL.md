# Process Source Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the base worksheet to deliver original postings with period, store, source account, and signed amount fields as required by the work order.

## Possible Strategies
1. **Expand Groups**: Apply `expand_period`, `expand_store`, and `expand_account` to materialize grouping keys.
2. **Index Accounts**: Use `index_accounts` to build the batch index linking source accounts to supplier record keys.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
4. **Publish**: Submit the worksheet for publication once all required outputs are present.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Group expansions and publication are critical steps in the workflow.
- **dependency-r02-r18**: `account_expanded` is essential for publication, as it ensures the original source account codes are materialized.
- **dependency-r02-r10**: The sequence `expand_store → index_accounts → expand_account → map_lines → publish` is valid for producing `mapped_rows` and successfully publishing.

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for publication).
2. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to generate `period_expanded` and `store_expanded` (required for publication).
3. **Index Accounts**: Use `index_accounts` to build the account index (`account_index`).
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
5. **Publish**: Use `publish` to submit the worksheet once all required outputs are present.

## Cautions
- Avoid reusing operations already performed by the supplier.
- Ensure group expansions are applied before mapping to avoid missing prerequisites.
- Verify that `account_expanded` is present before publishing, as it is a critical prerequisite.
- Single-use tools cannot be reapplied once performed.
- Current observations and environment feedback always override this skill.