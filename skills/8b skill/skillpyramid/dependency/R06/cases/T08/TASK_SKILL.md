# Year-End Totals Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line while preserving the year-end adjustment batch's separate entries.

## Possible Strategies
1. Load the account dictionary to enable indexing
2. Build account index linking source accounts to records
3. Map reporting lines to original postings
4. Aggregate totals by period/store using mapped data
5. Publish final worksheet with required output

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` must precede `index_accounts` (dependency-r06-r06)
- **Mapping Prerequisites**: `map_lines` requires both `account_index` and `store_expanded` (dependency-r06-r05)
- **Aggregation Dependency**: `aggregate` needs both `account_index` and `mapped_rows` (dependency-r06-r07)
- **Work Unit Limit**: Only 4 work units available - must optimize call count

## Execution Checklist
1. **Check Dictionary**: Use `load_dictionary` if `dictionary_attached` is missing
2. **Index Accounts**: Execute `index_accounts` after dictionary attachment
3. **Map Lines**: Run `map_lines` with existing `store_expanded` and new `account_index`
4. **Aggregate Totals**: Apply `aggregate` when both `account_index` and `mapped_rows` are available
5. **Verify Output**: Confirm `store_totals` contains signed totals per period/store/reporting line
6. **Preserve Entries**: Ensure adjustment batch entries remain unaltered in final output
7. **Publish**: Use `publish` when all prerequisites are met (no work units remaining)

## Cautions
- Do not use `aggregate` before `map_lines` - will void candidate
- Avoid expanding groups unnecessarily as source_rows are already available
- Monitor work units (4 available for processing steps)
- Ensure adjustment batch entries remain separate from aggregated totals
- Do not apply `expand_*` tools if source_rows are already present

Current observations and environment feedback always override this skill.