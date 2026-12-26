# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an account index (account_index) from the base worksheet to fulfill deliverables requiring source account-to-supplier key mapping.

## Possible Strategies
Directly execute `index_accounts` to produce account_index, ensuring no redundant expansions are performed. Verify base_worksheet contains required source data.

## Retrieved Lessons
- **group-expansion-for-output-unlocking**: Unlock required outputs by expanding specific groups if needed, but avoid unnecessary expansions when the target tool (index_accounts) does not require them.
- **dependency-r12-r01**: If account_expanded were required, expand_account would be needed, but index_accounts does not explicitly depend on it.
- **dependency-r12-r14**: Skip tools whose outputs are already in starting_stock. Since account_index is not in starting_stock, index_accounts is valid.

## Execution Checklist
1. **Verify base_worksheet availability**: Confirm base_worksheet is in starting_stock (it is).
2. **Check for existing account_index**: Ensure account_index is not already present in available_outputs (it is missing).
3. **Execute index_accounts**: Apply index_accounts to generate account_index (costs 1 work unit).
4. **Confirm account_index availability**: Verify account_index is now in available_outputs.
5. **Publish worksheet**: Use publish to submit the completed worksheet (costs 0 work units).

## Cautions
- Do not apply expand_account, expand_store, or expand_period unless index_accounts explicitly requires them (not the case here).
- Ensure base_worksheet contains the source data needed for index_accounts (confirmed by common_instructions).
- Monitor work unit consumption: index_accounts uses 1 unit, leaving 1 remaining for potential follow-up steps.

Current observations and environment feedback always override this skill.