# Deliver Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `account_index` output by applying the `index_accounts` tool directly to the base worksheet, as it is the sole tool that generates this specific deliverable.

## Possible Strategies
1. Confirm `account_index` is not already present via `inspect`.
2. Apply `index_accounts` to generate the required output.
3. Publish the worksheet once `account_index` is available.

## Retrieved Lessons
- **dependency-r09-r09**: While this skill involves expanding the account group, the base worksheet already contains the supplier's batch, making expansion unnecessary. Direct indexing is sufficient.
- **expand-group**: General group expansion patterns are not required here, as `index_accounts` operates directly on the base worksheet.

## Execution Checklist
1. **Check for `account_index`**: Use `inspect` to confirm the output is missing.  
2. **Apply `index_accounts`**: Execute the tool to produce `account_index`.  
3. **Publish**: Submit the worksheet once `account_index` is available.  

## Cautions
- Assumes the base worksheet is already structured for direct indexing. If expansion is required (e.g., for nested data), this workflow will fail.  
- Requires `base_worksheet` to be present in `starting_stock`.  
- No additional tools (`expand_account`, `load_dictionary`, etc.) are needed, as `index_accounts` operates independently.  

Current observations and environment feedback always override this skill.