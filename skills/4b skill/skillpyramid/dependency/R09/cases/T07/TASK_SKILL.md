# Mapping Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to each source account using the worksheet's processing tools, ensuring the required output `mapped_rows` is generated.

## Possible Strategies
1. Load the account dictionary to establish mapping schema
2. Expand the account group to unlock account-specific data
3. Map lines to source postings using the base worksheet as source_rows
4. Publish when `mapped_rows` is successfully generated

## Retrieved Lessons
- **Dictionary attachment is required** for line mapping (load_dictionary)
- **Account expansion** enables access to account-specific data (expand_account)
- **Map_lines** requires source_rows, which is provided by the base_worksheet in starting_stock
- **Publication** is valid when `mapped_rows` is present and prerequisites are met

## Execution Checklist
1. **Load dictionary**: Apply `load_dictionary` to attach account mappings
2. **Expand account**: Use `expand_account` to unlock account group data
3. **Map lines**: Execute `map_lines` using the base_worksheet as source_rows
4. **Publish**: Submit worksheet when `mapped_rows` is generated and all prerequisites are satisfied

## Cautions
- Ensure `load_dictionary` is applied before `map_lines`
- Verify `base_worksheet` contains source_rows (already in starting_stock)
- Avoid reapplying tools that have already been used (single-use processing)
- Confirm `mapped_rows` is present in available_outputs before publishing

Current observations and environment feedback always override this skill.