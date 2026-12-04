# Reporting Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured worksheet processing to deliver original postings with reporting lines assigned to each source account (`mapped_rows`)

## Possible Strategies
1. Attach account dictionary to enable indexing
2. Index accounts to link postings to supplier records
3. Expand store group to expose source rows
4. Map lines to assign reporting lines
5. Verify deliverable completeness before publication

## Retrieved Lessons
- From dependency-r06-r06: The sequence load_dictionary → index_accounts → map_lines → publish is necessary when starting from a base worksheet with pre-expanded groups and source rows
- From data-preparation-output-workflow: Expanding groups (account/period/store) is part of preparation phase to unlock source data
- From dependency-r06-r05: When account_expanded is already present, index_accounts → expand_store → map_lines sequence is optimal for generating mapped_rows

## Execution Checklist
1. Confirm `dictionary_attached` is present (use `load_dictionary` if missing)
2. Execute `index_accounts` to create account_index (prerequisite for mapping)
3. Expand store group using `expand_store` to generate source_rows
4. Apply `map_lines` to assign reporting lines to original postings
5. Use `inspect` to verify `mapped_rows` is present in available_outputs
6. Submit worksheet via `publish` when deliverable is complete

## Cautions
- Avoid redundant expansions (account_expanded is already in starting_stock)
- Verify index completion before mapping (index_accounts must precede map_lines)
- Respect work unit limits (sequence consumes 4 units: load_dictionary, index_accounts, expand_store, map_lines)
- Do not apply `aggregate` or other unnecessary operations
- If `source_rows` remain missing after expansion, consider expanding period group as alternative

Current observations and environment feedback always override this skill.