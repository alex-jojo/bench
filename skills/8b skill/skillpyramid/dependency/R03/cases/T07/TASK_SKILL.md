# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using group expansion, dictionary loading, account indexing, and line mapping to produce `mapped_rows` as the deliverable.

## Possible Strategies
1. Load the account dictionary to enable account expansion and mapping
2. Build the account index linking source accounts to supplier records
3. Expand the period group to unlock source rows for mapping
4. Assign reporting lines to original postings using `map_lines`
5. Publish the worksheet once `mapped_rows` is available

## Retrieved Lessons
- **load_dictionary**: Attach the account dictionary to the workbook to enable account expansion and mapping
- **index_accounts**: Build the account index linking source accounts to supplier record keys
- **expand_period**: Expand the period group to generate `period_expanded` output
- **map_lines**: Assign reporting lines to original postings to produce `mapped_rows`

## Execution Checklist
1. **Check dictionary attachment**: Use `load_dictionary` if `dictionary_attached` is missing from `available_outputs`
2. **Build account index**: Apply `index_accounts` to create `account_index` from `account_expanded`
3. **Expand period group**: Use `expand_period` to produce `period_expanded` output
4. **Map postings to lines**: Execute `map_lines` to generate `mapped_rows` from expanded data
5. **Verify completion**: Confirm `mapped_rows` appears in `available_outputs` before publishing

## Cautions
- Missing `dictionary_attached` will block account expansion and mapping
- Redundant expansions (e.g., expanding store when already expanded) waste calls
- Ensure `account_index` is created before mapping operations
- Validate all prerequisites are met before executing `map_lines`

Current observations and environment feedback always override this skill.