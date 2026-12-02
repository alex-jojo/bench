# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` containing original postings with period, store, source account, and signed amount by expanding required groups and publishing when deliverable is complete.

## Possible Strategies
Expand period, store, and account groups sequentially to unlock `source_rows` directly, as this deliverable does not require mapping or aggregation steps.

## Retrieved Lessons
- **Expand Groups Sequentially**: Use `expand_period`, `expand_store`, and `expand_account` in sequence to unlock `source_rows` (from dependency-r02-r08).
- **Avoid Unnecessary Steps**: Skip indexing and mapping since the deliverable is `source_rows`, not `mapped_rows` or `store_totals` (from dependency-r02-r05).
- **Work Unit Efficiency**: Use three expansion operations and one publish call within the 3 work unit limit.

## Execution Checklist
1. **Expand Period**: Call `expand_period` to generate `period_expanded` (1 call, 1 work unit).
2. **Expand Store**: Call `expand_store` to generate `store_expanded` (1 call, 1 work unit).
3. **Expand Account**: Call `expand_account` to generate `account_expanded` (1 call, 1 work unit).
4. **Publish**: Call `publish` to submit the worksheet with `source_rows` (1 call, 0 work units).

## Cautions
- **No Redundant Expansions**: Avoid expanding groups beyond period, store, and account as this could void the task.
- **Prerequisite Dependency**: Ensure `source_rows` becomes available after group expansions before publishing.
- **Work Unit Limit**: Only 3 work units are available, so expansions must be prioritized over other operations.

Current observations and environment feedback always override this skill.