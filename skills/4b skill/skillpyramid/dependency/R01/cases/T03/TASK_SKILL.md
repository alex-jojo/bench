# Reporting-Line Assignment Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts through worksheet expansions, dictionary attachments, and mapping workflows to generate the required mapped_rows output for publication.

## Possible Strategies
1. Expand the account group to access account-specific data.
2. Attach the account dictionary to enable mapping references.
3. Apply the mapping tool to assign reporting lines to source accounts.
4. Publish the completed worksheet once all prerequisites are met.

## Retrieved Lessons
- **Group Expansions**: Use `expand_account` to materialize account-specific data (dependency-r01-r03).
- **Dictionary Attachment**: Load the account dictionary via `load_dictionary` (dependency-r01-r06).
- **Mapping Workflow**: Apply `map_lines` after dictionary attachment and account expansion (dependency-r01-r06).

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for mapping).
2. **Attach Dictionary**: Run `load_dictionary` to attach the account dictionary (dictionary_attached).
3. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts (requires `dictionary_attached` and `account_expanded`).
4. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is generated.

## Cautions
- Avoid reusing already performed operations (e.g., `aggregate` or `index_accounts`) as they void the candidate.
- Ensure `dictionary_attached` is present before `map_lines` to prevent mapping errors.
- Verify that `account_expanded` is materialized before mapping.
- If `dictionary_attached` is pre-loaded (from starting stock), skip `load_dictionary`.
- Publication is only valid after `mapped_rows` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.