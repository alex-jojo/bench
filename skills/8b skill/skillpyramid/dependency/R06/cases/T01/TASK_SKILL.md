# Generate Account Index for Supplier Batch

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the account index linking source accounts to supplier record keys from the base worksheet and publish the result.

## Possible Strategies
1. Confirm base_worksheet is available (starting stock)
2. Execute index_accounts tool to produce account_index
3. Verify account_index is generated through inspection
4. Publish the completed worksheet

## Retrieved Lessons
- **dependency-r06-r04**: Directly generate account_index using index_accounts when dictionary_attached is present
- **dependency-r06-r19**: Publish only after confirming account_index is explicitly generated
- **dependency-r06-r08**: Avoid unnecessary group expansions (account/period/store) when account_index can be generated directly

## Execution Checklist
1. **Inspect Initial State**: Confirm base_worksheet is available (starting_stock includes "base_worksheet")
2. **Execute index_accounts**: Apply the index_accounts tool (costs 1 work unit, 1 call)
3. **Verify Output**: Use inspect to confirm account_index is in available_outputs
4. **Publish**: Submit worksheet via publish tool (costs 0 work units, 1 call)

## Cautions
- Requires exactly 1 work unit for index_accounts operation
- Must verify account_index availability before publishing
- Assumes base_worksheet contains required supplier batch data
- Does not require group expansions (account/period/store) for this specific deliverable

Current observations and environment feedback always override this skill.