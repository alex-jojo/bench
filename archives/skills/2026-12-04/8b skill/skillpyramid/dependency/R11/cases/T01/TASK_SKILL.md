# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by expanding the account group and invoking the `index_accounts` tool to link source accounts to supplier record keys.

## Possible Strategies
1. Expand the account group to unlock source data.
2. Apply the `index_accounts` tool to produce the required `account_index` output.
3. Publish the worksheet once the deliverable is fulfilled.

## Retrieved Lessons
- **expand-group-output**: Use `expand_account` to materialize `account_expanded` before indexing.
- **dependency-r11-r19**: Explicitly invoke `index_accounts` after ensuring prerequisite outputs are available.
- **dependency-r11-r08**: Group expansion unlocks source data required for indexing.

## Execution Checklist
1. **Expand Account Group**:  
   - Use `expand_account` to generate `account_expanded`.  
   - Confirm `account_expanded` appears in `available_outputs`.  
   - (1 call, 1 work unit)

2. **Index Accounts**:  
   - Invoke `index_accounts` to produce `account_index`.  
   - Verify `account_index` is added to `available_outputs`.  
   - (1 call, 1 work unit)

3. **Publish Worksheet**:  
   - Submit the worksheet with `publish` to fulfill the deliverable.  
   - Ensure no missing prerequisites or errors.  
   - (1 call, 0 work units)

## Cautions
- **Work Unit Limit**: Only 2 work units are available; avoid unnecessary steps.  
- **Prerequisite Checks**: Confirm `account_expanded` is generated before invoking `index_accounts`.  
- **No Redundant Expansions**: Avoid expanding groups if they are already available in `starting_stock`.  
- **Single Deliverable**: Only `account_index` is required; do not include additional outputs.  

Current observations and environment feedback always override this skill.