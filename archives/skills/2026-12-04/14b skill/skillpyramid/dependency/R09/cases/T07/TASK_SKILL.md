# Reporting-Line Mapping for Ledger Close

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data mapping task to deliver original postings with reporting lines assigned to each source account, using minimal processing calls.

## Possible Strategies
1. Expand account group to generate source rows (required for mapping)
2. Attach account dictionary to enable reporting line assignment
3. Map lines to source postings using the dictionary
4. Verify mapped_rows output and publish

## Retrieved Lessons
- **dependency-r09-r05**: Mapping requires dictionary attachment and account expansion to ensure source rows are available
- **dependency-r09-r15**: Map_lines operation fails without source_rows, which requires prior account expansion
- **dependency-r09-r06**: Sequence of index_accounts → load_dictionary → map_lines was successful in similar contexts

## Execution Checklist
1. Check if `account_expanded` is available in available_outputs:
   - If missing, execute `expand_account` (costs 1 call, 1 work unit)
2. Check if `dictionary_attached` is available:
   - If missing, execute `load_dictionary` (costs 1 call, 1 work unit)
3. Confirm `source_rows` are available (produced by expand_account)
4. Execute `map_lines` to generate `mapped_rows` (costs 1 call, 1 work unit)
5. Verify `mapped_rows` appears in available_outputs
6. Execute `publish` to complete the work order (costs 0 work units)

## Cautions
- Never apply `map_lines` without first generating `source_rows` through `expand_account`
- Monitor work_units (4 available) and remaining_calls (6) to avoid resource exhaustion
- If `account_index` is required but missing, consider `index_accounts` before load_dictionary
- Publication fails if deliverable requirements (mapped_rows) are not fully met
- Avoid redundant processing of supplier-provided outputs in starting_stock

Current observations and environment feedback always override this skill.