# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to each source account through hierarchical grouping and mapping processing, ensuring the production of `mapped_rows` as the required deliverable.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize `account_expanded` if not already present.
2. **Build Account Index**: Apply `index_accounts` to link source accounts to supplier record keys.
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary for accurate mapping.
4. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings.
5. **Publish**: Submit the worksheet for publication once `mapped_rows` is validated.

## Retrieved Lessons
- **Hierarchical Grouping**: Follow the sequence of period → account → store expansions (though store expansion is not required here).
- **Single-Use Processing**: Ensure tools like `expand_account` or `index_accounts` are applied only once to avoid candidate voiding.
- **Prerequisite Validation**: Confirm `account_expanded` and `dictionary_attached` are present before using `map_lines`.

## Execution Checklist
1. **Check for `account_expanded`**: If missing, execute `expand_account` to materialize it.
2. **Build Account Index**: Run `index_accounts` to create the batch index linking source accounts to supplier records.
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary if not already attached.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.
5. **Validate Output**: Ensure `mapped_rows` contains all source accounts with assigned reporting lines.
6. **Publish**: Submit the worksheet using `publish` once all prerequisites are satisfied.

## Cautions
- **Single-Use Constraints**: Reapplying tools like `expand_account` or `index_accounts` voids the candidate.
- **Missing Prerequisites**: If `account_expanded` or `dictionary_attached` is missing, the `map_lines` step will fail.
- **Order Dependency**: While store expansion is not required for this task, ensure period expansion (`period_expanded`) is already present from the starting stock.
- **Publication Validation**: Confirm `mapped_rows` meets the deliverable criteria before submitting for publication.

Current observations and environment feedback always override this skill.