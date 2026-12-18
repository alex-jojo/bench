# Deliver Account Index via Direct Indexing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` deliverable by directly applying the `index_accounts` tool to the base worksheet, bypassing intermediate expansions when the source data is already structured.

## Possible Strategies
1. Confirm the base worksheet is available (starting_stock) via inspection.
2. Apply the `index_accounts` tool to produce `account_index` directly.
3. Validate the output is available in `available_outputs` before publishing.

## Retrieved Lessons
- **dependency-r03-r19**: Use `index_accounts` directly if the base worksheet contains ungrouped source accounts. Group expansion (e.g., `expand_account`) is optional and only required if the base worksheet contains grouped data.
- **dependency-r03-r10**: Avoid redundant expansions since `store_expanded` is not required for this deliverable.

## Execution Checklist
- **Inspect**: Confirm `base_worksheet` is present in `available_outputs` (initially provided).  
- **Apply `index_accounts`**: Execute the tool to generate `account_index` from the base worksheet.  
- **Inspect Again**: Verify `account_index` appears in `available_outputs` after indexing.  
- **Publish**: Submit the worksheet once `account_index` is validated.  

## Cautions
- **Premature Publication**: Publishing before confirming `account_index` in `available_outputs` voids the deliverable.  
- **Unstructured Data**: If the base worksheet contains grouped accounts (e.g., `account_expanded`), this skill fails. Use `expand_account` first.  
- **Resource Limits**: Ensure remaining calls and work units suffice for the steps (max 4 calls, 2 work units).  

Current observations and environment feedback always override this skill.