# Year-End Adjustment Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-worksheet-processing to deliver `mapped_rows` with reporting lines assigned to source accounts, preserving year-end adjustment entries.

## Possible Strategies
1. Verify availability of `source_rows` (required for `map_lines`)
2. Expand store group if `source_rows` is missing
3. Apply `map_lines` using existing `account_index` and `dictionary_attached`
4. Publish when `mapped_rows` is generated

## Retrieved Lessons
- **dependency-r05-r06**: Confirmed that `map_lines` requires `account_index` and `dictionary_attached` (both present in starting_stock)
- **group-expansion-key-materialization**: Demonstrated that `expand_store` can generate `source_rows` when needed
- **dependency-r05-r07**: Validated that `map_lines` must precede `aggregate` and that work units are sufficient for this path

## Execution Checklist
1. [Check] Confirm `account_index` and `dictionary_attached` are in starting_stock
2. [Check] If `source_rows` is missing from available_outputs:
   - [Act] Apply `expand_store` to generate `source_rows`
3. [Act] Apply `map_lines` to assign reporting lines to source accounts
4. [Check] Verify `mapped_rows` appears in available_outputs
5. [Act] Use `publish` to submit the worksheet

## Cautions
- Avoid reusing `expand_account` or `index_accounts` as they are already performed
- Ensure `source_rows` is available before calling `map_lines`
- Verify work unit count (3 available) before executing operations
- Do not apply `aggregate` unless `mapped_rows` is explicitly required for totals

Current observations and environment feedback always override this skill.