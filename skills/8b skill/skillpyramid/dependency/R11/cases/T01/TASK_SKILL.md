# Account Index Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an account index by expanding the account group and executing the index_accounts tool to create the required output.

## Possible Strategies
1. Expand the account group using `expand_account` to produce `account_expanded`
2. Execute `index_accounts` to generate the `account_index` output
3. Publish the completed worksheet once the deliverable is confirmed

## Retrieved Lessons
- **Account Expansion Requirement**: The `account_expanded` output must be generated before `index_accounts` can be executed (from dependency-r11-r19)
- **Direct Publication**: If `index_accounts` produces the required `account_index` and confirmed via `inspect`, publication can be executed immediately (from dependency-r11-r04)
- **Single-Group Expansion**: The `direct-group-expansion` pattern applies for expanding account groups (from direct-group-expansion)

## Execution Checklist
1. **Check for Account Expansion**: Confirm `account_expanded` is not already available in `starting_stock`  
   - If missing: Execute `expand_account` to generate `account_expanded`  
2. **Verify Prerequisites**: Ensure no missing dependencies for `index_accounts`  
3. **Execute Index Accounts**: Run `index_accounts` to produce `account_index`  
4. **Confirm Output**: Use `inspect` to verify `account_index` is present and valid  
5. **Publish**: Submit the worksheet for delivery using `publish` when all requirements are met

## Cautions
- **Work Unit Limit**: Requires exactly 2 work units (1 for expansion, 1 for indexing)  
- **No Parallel Processing**: Steps must be executed sequentially to avoid voiding the candidate  
- **Prerequisite Dependency**: Missing `account_expanded` will cause `index_accounts` to fail  
- **Direct Publication Only**: Can only publish if `account_index` is directly generated and confirmed  

Current observations and environment feedback always override this skill.