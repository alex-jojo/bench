# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the map_lines tool to generate the required mapped_rows output for publication.

## Possible Strategies
1. **Index accounts** to create an account_index linking source accounts to supplier records.
2. **Expand the period** group to enable mapping of reporting lines to postings.
3. **Apply map_lines** to assign reporting lines to source accounts, producing the required mapped_rows output.
4. **Publish** the worksheet once mapped_rows is available.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Directly apply map_lines to generate mapped_rows when the required output is critical for publication.
- **dependency-r11-r17**: Map_lines should be used after account expansion (via index_accounts) to ensure proper linking of accounts to supplier records.
- **dependency-r11-r05**: Indexing accounts and expanding the period are necessary prerequisites for successful mapping.

## Execution Checklist
1. **Check for account_index**: Ensure `index_accounts` has been applied to create the account_index (produces `account_index`).  
2. **Expand the period**: Apply `expand_period` to generate `period_expanded` (produces `period_expanded`).  
3. **Apply map_lines**: Use `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.  
4. **Verify mapped_rows**: Confirm `mapped_rows` is available in `available_outputs`.  
5. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is confirmed.

## Cautions
- **Prerequisite checks**: Ensure `index_accounts` and `expand_period` are completed before applying `map_lines`. Missing prerequisites void the candidate.  
- **Single-use processing**: Reapplying `map_lines` after it has been used permanently voids the candidate.  
- **Avoid redundant expansions**: Do not expand `store_expanded` unless explicitly required by the deliverable.  
- **Publication dependency**: `publish` can only be executed when `mapped_rows` is explicitly generated.  

Current observations and environment feedback always override this skill.