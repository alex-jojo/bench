# Ledger Close Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to deliver one original posting per row with its period, store, source account, and signed amount by expanding account/store groups, mapping lines, and publishing when the deliverable is met.

## Possible Strategies
1. Expand account and store groups to expose necessary data layers.
2. Load the account dictionary to enable accurate mapping of source accounts.
3. Map lines to assign reporting lines to original postings, generating mapped_rows.
4. Validate that the worksheet contains the required fields (period, store, source account, signed amount) in mapped_rows.
5. Publish the worksheet once the deliverable is satisfied.

## Retrieved Lessons
- **tool-driven-output-materialization-and-publication-workflow**: Ensure sequential tool application to generate missing outputs (e.g., account_expanded, store_expanded) before publication.
- **dependency-r07-r08**: Expanding account, period, and store groups in sequence unlocks source_rows for publication.
- **dependency-r07-r10**: Mapping lines requires prior expansion of account/store groups and dictionary attachment.

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for mapping lines).
2. **Expand Store Group**: Use `expand_store` to generate `store_expanded` (required for mapping lines).
3. **Load Account Dictionary**: Use `load_dictionary` to attach the account dictionary (previously in starting_stock).
4. **Map Lines**: Use `map_lines` to assign reporting lines, producing `mapped_rows` (replaces `source_rows`).
5. **Validate Output**: Confirm `mapped_rows` contains period, store, source account, and signed amount fields.
6. **Publish**: Use `publish` to submit the worksheet once all prerequisites are met.

## Cautions
- **Single-Use Operations**: Avoid reapplying tools already performed (e.g., `expand_account` if already used).
- **Prerequisite Checks**: Ensure `account_expanded` and `store_expanded` are present before calling `map_lines`.
- **Work Unit Constraints**: Use work units efficiently; avoid redundant steps.
- **Publication Timing**: Publish only when `mapped_rows` meet the target specification.

Current observations and environment feedback always override this skill.