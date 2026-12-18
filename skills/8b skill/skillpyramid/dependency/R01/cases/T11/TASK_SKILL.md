# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with period, store, source account, and signed amount from base worksheet and period_expanded inputs.

## Possible Strategies
1. Expand store group to access store-level data
2. Load account dictionary for mapping
3. Expand account group to enable mapping
4. Map lines to assign required fields
5. Verify output meets source_rows requirements

## Retrieved Lessons
- Use expand-group for sequential store/account expansion
- Load dictionary before mapping operations
- Map_lines requires expanded groups for field assignment
- Publish only when source_rows are fully formed

## Execution Checklist
1. **Check Period Expansion**: Confirm period_expanded is available (already in starting_stock)
2. **Expand Store Group**: Use `expand_store` to expose store group
3. **Load Dictionary**: Attach account dictionary via `load_dictionary`
4. **Expand Account Group**: Use `expand_account` to expose account group
5. **Map Lines**: Apply `map_lines` to assign reporting lines with required fields
6. **Verify Output**: Use `inspect` to confirm source_rows contains period, store, source account, and signed amount
7. **Publish**: Submit worksheet with `publish` when requirements are met

## Cautions
- Limited work units (2) require efficient processing
- Ensure all prerequisites (dictionary, expanded groups) are met before mapping
- Monitor remaining calls (4) and avoid redundant operations
- Verify `source_rows` contains all required fields before publication