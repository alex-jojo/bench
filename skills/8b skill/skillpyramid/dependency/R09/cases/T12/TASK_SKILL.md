# Year-End Reporting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines using expanded groups and the account dictionary, ensuring year-end adjustment batch entries remain separate with equal signed amounts.

## Possible Strategies
1. Confirm `dictionary_attached` is available (already in starting_stock)
2. Expand account group to unlock source_rows via `expand_account`
3. Execute `map_lines` with expanded groups and dictionary for line assignment
4. Validate `mapped_rows` contains all source postings without batch merging
5. Publish final worksheet with preserved batch entries

## Retrieved Lessons
- **Group Expansion First**: Must expand account group before mapping (from dependency-r09-r10)
- **Dictionary Dependency**: Requires `dictionary_attached` for accurate mapping (from dependency-r09-r17)
- **Single-Use Mapping**: `map_lines` is irreversible - must succeed on first attempt (from dependency-r09-r06)
- **Batch Preservation**: Must avoid aggregating year-end adjustments (from dependency-r09-r16)

## Execution Checklist
1. **Verify Prerequisites**: 
   - Check `dictionary_attached` exists via `inspect` (already in starting_stock)
   - Confirm `store_expanded` is available (from starting_stock)
2. **Expand Account Group**: 
   - Execute `expand_account` to produce `account_expanded` (missing in initially_missing_outputs)
3. **Map Lines**: 
   - Apply `map_lines` with expanded groups and dictionary for line assignment
4. **Validate Output**: 
   - Use `inspect` to confirm `mapped_rows` contains all source postings
   - Ensure year-end adjustments remain separate with equal signed amounts
5. **Publish**: 
   - Execute `publish` when `mapped_rows` is complete and valid

## Cautions
- **No Redundant Expansions**: Account group must be expanded exactly once
- **Dictionary Dependency**: Cannot skip `dictionary_attached` even if account_index is present
- **Batch Separation**: Avoid using `aggregate` to prevent merging year-end adjustments
- **Work Unit Limit**: 3 work units available - ensure mapping succeeds on first attempt

Current observations and environment feedback always override this skill.