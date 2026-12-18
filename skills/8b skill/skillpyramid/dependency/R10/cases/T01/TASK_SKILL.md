# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` deliverable by expanding the account group and building the batch index from the base worksheet data.

## Possible Strategies
1. Check if `account_expanded` is available via inspection
2. Expand the account group using `expand_account` if needed
3. Execute `index_accounts` to create the batch index
4. Verify `account_index` is in `available_outputs`
5. Publish the final deliverable

## Retrieved Lessons
- Use `expand_account` to expand the account group when `account_expanded` is missing
- Directly apply `index_accounts` to build the batch index from the base worksheet
- Always verify `account_index` availability before publishing

## Execution Checklist
- [ ] Inspect worksheet to confirm `base_worksheet` is available
- [ ] Check if `account_expanded` exists in `available_outputs`
- [ ] If `account_expanded` is missing: 
  - Execute `expand_account` to generate it
- [ ] Execute `index_accounts` to create `account_index`
- [ ] Confirm `account_index` appears in `available_outputs`
- [ ] Publish worksheet to submit deliverable

## Cautions
- Requires 2 work units for expansion and indexing
- Assumes base worksheet contains necessary source account data
- Publication ends the order immediately after submission
- Cannot be used with other grouping expansions or mappings
- Verify all prerequisites are met before executing `index_accounts`