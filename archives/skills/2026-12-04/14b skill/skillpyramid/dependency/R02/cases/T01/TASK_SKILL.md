# Account Index Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-indexing task to produce an account index linking source accounts to supplier record keys from the base worksheet.

## Possible Strategies
Directly apply `index_accounts` on the base_worksheet to generate the required `account_index` output, then publish when complete. This avoids unnecessary expansions and leverages the direct indexing capability.

## Retrieved Lessons
- **dependency-r02-r05**: Account expansion may be needed for complex mappings but is not required for direct indexing when source data is available in the base worksheet.
- **index-accounts-map-lines**: Shared workflow pattern for account-related transformations, but only the indexing step is needed here.
- **dependency-r02-r08**: Expansion operations are prerequisites for some workflows but not required for direct indexing when the base worksheet contains necessary data.

## Execution Checklist
1. Confirm `base_worksheet` contains source account data (already present per task setup)
2. Apply `index_accounts` to generate `account_index` (costs 1 work unit)
3. Verify `account_index` appears in `available_outputs` 
4. Apply `publish` to submit the completed worksheet (costs 0 work units)

## Cautions
- Ensure `index_accounts` has no unmet prerequisites (dictionary or source data dependencies not explicitly stated in tool description)
- Monitor work_units (max 2) and remaining_calls (max 4) to avoid resource exhaustion
- Avoid redundant expansions if base_worksheet already contains required data

Current observations and environment feedback always override this skill.