# Source Row Materialization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet data preparation to deliver source_rows containing financial dimensions (period, store, account, signed amount)

## Possible Strategies
1. Expand account and period groups to unlock source_rows via hierarchical dependencies
2. Verify output availability before publication
3. Optimize for minimal work unit consumption

## Retrieved Lessons
- From dependency-r03-r08: Sequential expansion of account/period groups enables source_rows generation
- From data-preparation-hierarchical-workflow: Group expansion must precede mapping/aggregation
- From dependency-r03-r20: Period expansion is critical for source row materialization

## Execution Checklist
1. Confirm missing outputs: account_expanded, period_expanded, source_rows
2. Apply expand_account to generate account_expanded (uses 1 work unit)
3. Apply expand_period to generate period_expanded (uses 1 work unit)
4. Verify source_rows appears in available_outputs
5. Execute publish when source_rows is complete (zero work unit cost)

## Cautions
- Avoid redundant expansions: store_expanded is already in starting_stock
- Monitor work unit consumption: only 2 units available for expansions
- Do not apply map_lines or aggregate unless deliverable requires derived outputs
- Publication fails if source_rows is incomplete or prerequisites unmet

Current observations and environment feedback always override this skill.