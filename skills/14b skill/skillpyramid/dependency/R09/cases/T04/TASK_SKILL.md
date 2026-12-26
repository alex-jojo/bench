# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate worksheet data into period-store-reporting-line totals for store close schedules, meeting deliverable requirements with minimal calls.

## Possible Strategies
1. Expand store and period groups to materialize grouping keys (store_expanded, period_expanded)
2. Expand account group to unlock source_rows if needed
3. Map original postings to reporting lines (mapped_rows)
4. Aggregate using period-store-reporting-line keys to produce store_totals
5. Publish immediately upon meeting deliverable requirements

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Expand store/period groups first to materialize grouping keys required for aggregation
- **dependency-r09-r07**: Optimize for minimal calls by skipping unnecessary expansion steps when starting_stock already contains required keys
- **dependency-r09-r05**: Expand account group (expand_account) to expose source_rows if required for mapping operations

## Execution Checklist
1. Verify available_outputs contains base_worksheet (starting_stock)
2. Check if store_expanded and period_expanded are missing - if so:
   - Apply expand_store (cost: 1 work unit, 1 call)
   - Apply expand_period (cost: 1 work unit, 1 call)
3. Check if source_rows is missing - if so:
   - Apply expand_account (cost: 1 work unit, 1 call)
4. Apply map_lines (cost: 1 work unit, 1 call) to produce mapped_rows
5. Apply aggregate (cost: 1 work unit, 1 call) using period-store-reporting-line grouping keys to produce store_totals
6. Confirm store_totals is available in available_outputs
7. Apply publish (cost: 0 work units, 1 call) to submit deliverable

## Cautions
- Processing is single-use: Avoid redundant operations that would void the candidate
- Work units (7 available) must cover all required steps - prioritize essential operations
- Ensure expand operations complete before mapping/aggregation
- Confirm source_rows availability before mapping
- Publish immediately after store_totals is available to avoid overwriting data

Current observations and environment feedback always override this skill.