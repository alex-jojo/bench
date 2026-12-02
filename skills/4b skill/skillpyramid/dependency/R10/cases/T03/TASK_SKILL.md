# Mapping Reporting Lines to Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by loading the account dictionary, expanding account groups, and applying mapping to generate `mapped_rows`.

## Possible Strategies
1. **Load the account dictionary** to attach the supplier's account dictionary.
2. **Expand the period group** to ensure context for account expansion.
3. **Expand the account group** to materialize account-specific data.
4. **Map lines** to assign reporting lines to source postings.
5. **Publish** the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **dependency-r10-r07**: The sequence `index_accounts → map_lines → publish` is valid for reporting-line mapping, though `index_accounts` may be redundant if `dictionary_attached` is already available.
- **sequential-group-expansion-mapping**: Group expansions (store → period → account) are required to generate context for mapping, though `store_expanded` is preloaded in this task.
- **dependency-r10-r03**: Expanding store, period, and account groups in sequence is critical for generating `source_rows`, which enables successful publication.

## Execution Checklist
- **Load the account dictionary** (`load_dictionary`) to attach the supplier's account dictionary.
- **Expand the period group** (`expand_period`) to ensure period-group context is available for account expansion.
- **Expand the account group** (`expand_account`) to materialize account-specific data.
- **Map lines** (`map_lines`) to assign reporting lines to source postings, generating `mapped_rows`.
- **Publish** (`publish`) the worksheet once `mapped_rows` is confirmed in `available_outputs`.

## Cautions
- Avoid reapplying already performed operations (e.g., `expand_account` if already applied).
- Ensure `dictionary_attached` is loaded before mapping to avoid errors.
- Verify that `mapped_rows` is explicitly present in `available_outputs` before publishing.
- If `period_expanded` is preloaded (as in this task), skip re-expanding it.
- Do not apply `aggregate` or `store_totals` unless the deliverable explicitly requires them.

Current observations and environment feedback always override this skill.