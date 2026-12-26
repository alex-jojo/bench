# Store Total Optimization Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data aggregation to deliver store_totals matching period-store-reporting-line grouping requirements using minimal processing calls

## Possible Strategies
Leverage pre-expanded account groups and validate prerequisites before executing mapping and aggregation steps. Prioritize reuse of available outputs to avoid redundant expansions.

## Retrieved Lessons
- From dependency-r12-r07: When pre-expanded groups are available, load_dictionary → map_lines → aggregate sequence achieves store_totals with minimal calls
- From dependency-r12-r06: Indexing and dictionary loading are prerequisites for mapping operations
- From structured-data-processing-workflow: Validate tool prerequisites through inspection before applying operations

## Execution Checklist
1. Verify account_expanded is available (already in starting_stock)
2. Expand period and store groups if missing (expand_period, expand_store)
3. Confirm source_rows availability (generated through expansions)
4. Load account dictionary (load_dictionary)
5. Build account index (index_accounts)
6. Map postings to reporting lines (map_lines)
7. Aggregate by period-store-reporting-line (aggregate)
8. Publish when store_totals is available

## Cautions
- Avoid re-expanding groups already present in starting_stock
- Monitor work unit consumption (6 units available for 6 steps)
- Verify aggregation keys match required period-store-reporting-line grouping
- If any step fails, inspect available_outputs to diagnose missing prerequisites
- Publication requires exactly store_totals output matching deliverable specification

Current observations and environment feedback always override this skill.