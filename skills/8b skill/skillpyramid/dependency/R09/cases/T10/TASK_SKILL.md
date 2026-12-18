# Ledger Close Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals per period and reporting line by expanding groups, mapping account lines, and aggregating results.

## Possible Strategies
1. Expand required groups (account) to enable mapping
2. Map source data to reporting lines using dictionary and expanded groups
3. Aggregate mapped data into store totals by period/store
4. Validate output completeness before publishing

## Retrieved Lessons
- **Group Expansion First**: Must expand account group before mapping (dependency-r09-r17)
- **Dictionary Dependency**: Requires dictionary_attached from starting_stock (dependency-r09-r16)
- **Single-Use Constraints**: Reapplying operations after success voids the candidate (dependency-r09-r05)
- **Prerequisite Validation**: Verify group expansions and dictionary attachment before mapping (dependency-r09-r16)

## Execution Checklist
1. **Check Initial State**: Confirm `account_expanded` is missing from `available_outputs`  
2. **Expand Account Group**: Use `expand_account` to produce `account_expanded`  
3. **Verify Dictionary**: Confirm `dictionary_attached` exists from starting_stock  
4. **Map Lines**: Apply `map_lines` with expanded account group and dictionary  
5. **Aggregate Totals**: Use `aggregate` to produce `store_totals` from `mapped_rows`  
6. **Publish Results**: Submit worksheet via `publish` when `store_totals` is available  

## Cautions
- Missing `account_expanded` or `dictionary_attached` blocks mapping  
- Reusing `expand_account` or `map_lines` after success voids the candidate  
- Limited work units (5) require efficient operation ordering  
- Ensure `store_totals` contains period/store/reporting line dimensions  

Current observations and environment feedback always override this skill.