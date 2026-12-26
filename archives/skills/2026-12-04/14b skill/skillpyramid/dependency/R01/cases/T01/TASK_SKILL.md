# Account Index Handoff Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a worksheet index mapping source account codes to supplier record keys through structured expansion and indexing operations.

## Possible Strategies
Follow a two-step process: 
1. Expand account groups to expose source account data
2. Apply index_accounts to create the required account_index output

## Retrieved Lessons
- From *dependency-r01-r09*: Expanding the account group (`expand_account`) is required before indexing can occur, as it materializes the source data needed for the index.
- From *hierarchical-worksheet-preparation*: Tool sequences must respect prerequisites to avoid voiding the candidate (e.g., expanding before indexing).
- From *dependency-r01-r06*: Resource constraints require minimal calls - only essential operations should be performed.

## Execution Checklist
1. **Verify base worksheet contains account data**  
   - Confirm starting_stock includes base_worksheet
   - Check initial_missing_outputs for account_expanded

2. **Expand account groups if necessary**  
   - Use `expand_account` to produce `account_expanded`  
   - (Only required if account_expanded is missing from starting_stock)

3. **Execute index_accounts tool**  
   - Apply `index_accounts` to create `account_index`  
   - This requires `account_expanded` to be available

4. **Confirm output matches required deliverable**  
   - Use `inspect` to verify `account_index` is present  
   - Ensure output naming matches exactly (no substitutions)

5. **Publish final worksheet**  
   - Use `publish` when required output is confirmed  
   - (No other outputs like `mapped_rows` or `store_totals` are needed)

## Cautions
- Avoid redundant expansions that consume work units without benefit
- Ensure account groups are expanded before indexing (missing this voids the candidate)
- Verify output naming matches required deliverable exactly (e.g., `account_index` vs `account_indexed`)
- Work units are limited (only 2 available) - optimize by skipping unnecessary steps like `load_dictionary` or `map_lines` when not required

Current observations and environment feedback always override this skill.