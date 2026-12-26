# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an account index (account_index) linking source account codes to supplier record keys from a base worksheet, following required dependencies.

## Possible Strategies
1. Expand account groups to unlock source data
2. Apply index_accounts directly to produce account_index
3. Verify output completeness before publication

## Retrieved Lessons
- **work-order-processing-abstract**: Group expansion (expand_account) is often required before indexing operations
- **dependency-r01-r09**: Account expansion (expand_account) is a prerequisite for index_accounts to produce account_index
- **dependency-r01-r04**: Dictionary attachment may be required for batch handoff tasks, but not explicitly needed here

## Execution Checklist
1. **Verify base_worksheet availability** in starting_stock
2. **Expand account group** if account_expanded is missing (check available_outputs)
3. **Apply index_accounts** to produce account_index (consumes 1 work unit)
4. **Confirm account_index** is present in available_outputs
5. **Publish** when account_index is complete (consumes 0 work units)

## Cautions
- Avoid redundant expansions (account/period/store) unless explicitly required by output dependencies
- Monitor work_units: 2 units available, sufficient for expand_account + index_accounts
- Verify account_expanded is present before applying index_accounts
- Publication requires complete fulfillment of deliverable outputs

Current observations and environment feedback always override this skill.