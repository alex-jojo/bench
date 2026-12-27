# Reporting-Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using dictionary attachment and mapping workflows to produce `mapped_rows`.

## Possible Strategies
1. **Expand Account Group**: Open the account group to materialize `account_expanded`.
2. **Load Dictionary**: Attach the account dictionary to enable mapping.
3. **Index Accounts**: Build an account index for mapping.
4. **Map Lines**: Assign reporting lines to source accounts.
5. **Publish**: Submit the worksheet for publication once all prerequisites are met.

## Retrieved Lessons
- **dictionary_attachment_workflow**: Load the account dictionary before mapping.
- **account_index_required**: Index accounts to ensure mapping accuracy.
- **minimal_call_sequence**: Expand account group first, then proceed to mapping and publication.

## Execution Checklist
- **Check for `account_expanded`**: If missing, apply `expand_account`.
- **Check for `dictionary_attached`**: If missing, apply `load_dictionary`.
- **Check for `account_index`**: If missing, apply `index_accounts`.
- **Apply `map_lines`**: Assign reporting lines to source accounts.
- **Publish**: Submit the worksheet for publication once `mapped_rows` is produced.

## Cautions
- Missing `dictionary_attached` or `account_index` invalidates `map_lines`.
- Reusing already applied operations (e.g., `aggregate`) voids the candidate.
- Ensure `source_rows` are preserved before mapping.
- Publication is only valid after all required outputs (`mapped_rows`) are materialized.

Current observations and environment feedback always override this skill.