# Map Lines with Indexed Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to assign reporting lines to original postings while preserving year-end adjustments, using pre-attached account dictionary and index.

## Possible Strategies
Leverage existing `account_index` and `dictionary_attached` from starting_stock to directly execute `map_lines`, avoiding redundant expansion steps. Confirm `source_rows` availability; if missing, use `expand_store` to unlock them before mapping.

## Retrieved Lessons
- **dependency-r07-r06** confirms `load_dictionary` and `index_accounts` must precede `map_lines`, but these are already satisfied by starting_stock.
- **dependency-r07-r07** validates the direct `index_accounts → map_lines` sequence when prerequisites are met.
- **dependency-r07-r10** notes `expand_store` may be required to unlock `source_rows` if they are missing from available outputs.

## Execution Checklist
1. Confirm `account_index` and `dictionary_attached` are present in starting_stock (they are).
2. Check if `source_rows` are available in available_outputs:
   - If missing, execute `expand_store` to produce `store_expanded` and unlock `source_rows`.
3. Execute `map_lines` to generate `mapped_rows` (required output).
4. Verify `mapped_rows` contains original postings with reporting lines assigned and year-end adjustments preserved.
5. Call `publish` to submit the worksheet.

## Cautions
- Avoid calling `load_dictionary` or `index_accounts` as they are already satisfied by starting_stock.
- Ensure `source_rows` are accessible before `map_lines` to prevent voiding the candidate.
- Year-end adjustments must remain intact; verify no unintended modifications occur during mapping.
- If `work_units` drop below 1 during execution, `map_lines` will have no effect.

Current observations and environment feedback always override this skill.