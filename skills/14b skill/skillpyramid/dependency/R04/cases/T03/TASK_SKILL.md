# Reporting Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver original postings with reporting lines assigned to each source account via `mapped_rows`.

## Possible Strategies
1. Unlock `source_rows` by expanding the period group if missing.
2. Attach the account dictionary if not already present.
3. Apply `map_lines` to assign reporting lines to postings.
4. Verify `mapped_rows` is available before publishing.

## Retrieved Lessons
- **group-expansion-sequence-for-data-unlocking**: Sequential group expansion (store → account → period) unlocks nested data, but period expansion alone may suffice for `source_rows`.
- **dependency-r04-r05**: Direct mapping via `map_lines` is sufficient if prerequisites (dictionary, period expansion) are met.
- **dependency-r04-r20**: Avoid unnecessary steps like aggregation or redundant expansions if the deliverable is `mapped_rows`.

## Execution Checklist
1. **Inspect** the worksheet to confirm `source_rows` is missing from `available_outputs`.
2. **Expand period group** (`expand_period`) to unlock `source_rows` if required.
3. **Load dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.
4. **Map lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.
5. **Publish** when `mapped_rows` is confirmed in `available_outputs`.

## Cautions
- Do not apply `map_lines` without first ensuring `source_rows` and `dictionary_attached` are present.
- Avoid redundant expansions (e.g., `expand_store` or `expand_account`) unless `available_outputs` indicates nested dependencies.
- If `dictionary_attached` is already present in `starting_stock`, skip `load_dictionary`.

Current observations and environment feedback always override this skill.