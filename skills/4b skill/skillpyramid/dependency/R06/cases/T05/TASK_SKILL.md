# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the `map_lines` tool, leveraging pre-existing `account_expanded` data and required output `mapped_rows`.

## Possible Strategies
1. **Materialize Grouped Data**: Ensure `account_index` is available by running `index_accounts`.  
2. **Expand Period and Store**: Use `expand_period` and `expand_store` to generate `period_expanded` and `store_expanded`.  
3. **Map Lines**: Execute `map_lines` to assign reporting lines and produce `mapped_rows`.  
4. **Publish**: Submit the worksheet once `mapped_rows` is achieved.

## Retrieved Lessons
- **group-oriented-workflow-for-worksheet-preparation**: Group expansions (account, period, store) must precede mapping/indexing.  
- **dependency-r06-r10**: `map_lines` requires `period_expanded`, `store_expanded`, and `account_index` for valid reporting-line assignment.  

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `account_expanded` is available (starting stock).  
   - Verify `account_index` is missing; if so, run `index_accounts`.  
2. **Expand Period and Store**:  
   - Run `expand_period` to generate `period_expanded`.  
   - Run `expand_store` to generate `store_expanded`.  
3. **Map Lines**:  
   - Run `map_lines` to produce `mapped_rows`.  
4. **Publish**:  
   - Execute `publish` when `mapped_rows` is present and no irreversible failures occur.  

## Cautions
- **Irreversible Operations**: Once `expand_account`, `index_accounts`, or `map_lines` are applied, they cannot be repeated.  
- **Work Unit Constraints**: Each operation (except `publish`) consumes 1 work unit. Plan steps to stay within the 5 work unit limit.  
- **Missing Inputs**: If `dictionary_attached` is missing, `map_lines` may fail; consider `load_dictionary` first.  

Current observations and environment feedback always override this skill.