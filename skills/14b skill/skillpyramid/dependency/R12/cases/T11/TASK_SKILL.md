# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data processing to deliver source_rows containing period, store, source account, and signed amount for each original posting.

## Possible Strategies
Follow a modular workflow: 
1. Expand required nested groups (store/period) if not already available
2. Validate worksheet completeness through prerequisite checks
3. Publish when deliverable criteria are met

## Retrieved Lessons
- From dependency-r12-r20: Expanding store/period groups is critical for unlocking source_rows, as demonstrated in trajectory R20 where source_rows became available after expanding period groups.
- From structured-data-processing-workflow: Prioritize prerequisite validation and modular tool sequencing to avoid redundant operations.
- From dependency-r12-r08: Confirm that expanding all required groups (account, store, period) was sufficient to generate source_rows in prior successful trajectories.

## Execution Checklist
1. **Check available outputs**: Confirm store_expanded and period_expanded are missing from starting_stock (they are in initially_missing_outputs).
2. **Expand store group**: Apply `expand_store` to unlock store data (costs 1 work unit).
3. **Expand period group**: Apply `expand_period` to unlock period data (costs 1 work unit).
4. **Verify source_rows availability**: After expansions, check if source_rows are now in available_outputs.
5. **Publish**: Submit worksheet using `publish` when source_rows meet deliverable requirements (period, store, source account, signed amount).

## Cautions
- Avoid redundant expansions: Only expand groups that are explicitly missing from starting_stock.
- Respect work unit limits: Only 2 work units available, so expansions must be prioritized over other operations.
- Validate field completeness: Ensure source_rows contain all required fields (period, store, source account, signed amount) before publishing.

Current observations and environment feedback always override this skill.