# Reporting-Line Assignment Workflow with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using group expansion, dictionary loading, account indexing, and mapping workflows to produce `mapped_rows` as the deliverable.

## Possible Strategies
1. Load the account dictionary to attach it to the workbook
2. Expand account and period groups to unlock source_rows
3. Build account index linking source accounts to supplier record keys
4. Map original postings to reporting lines using `map_lines`
5. Publish the worksheet with `publish` once `mapped_rows` is available

## Retrieved Lessons
- **dependency-r03-r10**: Requires dictionary_attached, sequential account/period expansion, and mapping workflow
- **expand-group**: Provides pattern for expanding store/account/period groups
- **dependency-r03-r15**: Emphasizes mapping requires expanded group outputs and dictionary attachment

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary to the workbook
2. **Expand Account**: Apply `expand_account` to generate `account_expanded` output
3. **Index Accounts**: Use `index_accounts` to create `account_index` linking source accounts to reporting keys
4. **Expand Period**: Apply `expand_period` to generate `period_expanded` output
5. **Map Lines**: Execute `map_lines` to produce `mapped_rows` from expanded group data
6. **Publish**: Use `publish` to submit the worksheet with `mapped_rows` as the deliverable

## Cautions
- Ensure `dictionary_attached` is created before account expansion
- Verify `account_expanded` and `period_expanded` are available before mapping
- Monitor remaining_calls (7) and work_units (5) to optimize processing order
- Do not skip group expansion steps as they are prerequisites for mapping
- Confirm `mapped_rows` appears in `available_outputs` before publishing

Current observations and environment feedback always override this skill.