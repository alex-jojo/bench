# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet data processing to deliver `mapped_rows` by assigning reporting lines to source accounts

## Possible Strategies
Execute a sequence of dictionary attachment, account indexing, and line mapping operations. Prioritize minimal calls by reusing existing expanded groups and verifying prerequisites before mapping.

## Retrieved Lessons
- **dependency-r11-r06**: Mapping requires dictionary attachment and indexing. The minimal path is `load_dictionary` → `index_accounts` → `map_lines` → `publish` when source data is already available.
- **dependency-r11-r10**: Expanding store and period groups may be necessary to unlock structural data like `source_rows` if they are missing from the starting stock.
- **dependency-r11-r07**: Ensure `index_accounts` precedes `map_lines` to satisfy dependency chains.

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `account_expanded` is present (already in starting_stock)
   - Check if `source_rows` is available (inspect worksheet)
2. **Unlock structural data**:
   - If `source_rows` is missing, execute `expand_period` to generate it
3. **Prepare mapping context**:
   - Execute `load_dictionary` to attach the account dictionary
   - Execute `index_accounts` to build the account index
4. **Apply mapping**:
   - Execute `map_lines` to assign reporting lines to source accounts
5. **Finalize**:
   - Confirm `mapped_rows` is in available_outputs
   - Execute `publish` to submit the deliverable

## Cautions
- Avoid redundant expansions of already-processed groups (e.g., `account_expanded` is already in starting_stock)
- Ensure sufficient work units remain for critical operations (5 work_units available)
- Verify `source_rows` is available before executing `map_lines` to prevent failed operations
- Do not execute `aggregate` or other unrelated operations for this deliverable

Current observations and environment feedback always override this skill.