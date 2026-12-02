# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-processing task to generate `mapped_rows` by indexing accounts and mapping source postings to reporting lines.

## Possible Strategies
1. Expand account groups to expose source data
2. Index accounts using the attached dictionary
3. Map source postings to reporting lines
4. Verify output meets deliverable requirements

## Retrieved Lessons
- From dependency-r02-r05: Expand account group to generate mapped_rows via index-accounts-map-lines workflow
- From index-accounts-map-lines: Reusable atomic capability to index accounts and map source rows
- From dependency-r02-r08: Expanding period/store/account groups enables source rows for publication

## Execution Checklist
1. Confirm `dictionary_attached` is present (use `load_dictionary` if missing)
2. Apply `expand_account` to expose `source_rows`
3. Apply `index_accounts` to create `account_index`
4. Apply `map_lines` to assign reporting lines to source postings
5. Verify `mapped_rows` appears in available_outputs
6. Apply `publish` when deliverable is complete

## Cautions
- Avoid redundant expansions of period/store groups when account expansion is required
- Verify work_units availability before processing (4 units required for full workflow)
- Do not overwrite supplier-provided starting_stock (base_worksheet, period_expanded, store_expanded)
- Ensure `dictionary_attached` is present before indexing accounts
- Publication succeeds only when `mapped_rows` meets deliverable requirements

Current observations and environment feedback always override this skill.