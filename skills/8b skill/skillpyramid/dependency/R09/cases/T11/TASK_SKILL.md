# Source Posting Expansion for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Expand period and account groups to unlock source postings with period, store, source account, and signed amount metadata for delivery.

## Possible Strategies
1. Expand remaining groups (period and account) using `expand_period` and `expand_account` since `store_expanded` is already available in starting_stock.
2. Verify group expansions complete before publishing `source_rows`.

## Retrieved Lessons
- **dependency-r09-r08**: Sequential expansion of store → period → account groups is standard, but store_expanded is already available.
- **dependency-r09-r10**: Group expansions (period/account) are prerequisites for mapping, but mapping is not required here.
- **dependency-r09-r01**: Store expansion is already fulfilled via `store_expanded` in starting_stock.

## Execution Checklist
- [ ] Confirm `period_expanded` is missing from `available_outputs` (initially_missing_outputs includes it)
- [ ] Confirm `account_expanded` is missing from `available_outputs` (initially_missing_outputs includes it)
- [ ] Use `expand_period` to produce `period_expanded` (costs 1 call, 1 work unit)
- [ ] Use `expand_account` to produce `account_expanded` (costs 1 call, 1 work unit)
- [ ] Verify both `period_expanded` and `account_expanded` appear in `available_outputs` after expansions
- [ ] Publish `source_rows` once all expansions complete (costs 0 calls, 0 work units)

## Cautions
- Work units limit: Only 2 work units available - prioritize essential expansions
- Call limit: 4 remaining calls - expansions use 2 calls, leaving 2 for verification
- Ensure period/account groups are outermost remaining groups before expansion
- Do not apply expansions after `source_rows` becomes available (single-use rule)
- Monitor `available_outputs` after each operation to confirm progress

Current observations and environment feedback always override this skill.