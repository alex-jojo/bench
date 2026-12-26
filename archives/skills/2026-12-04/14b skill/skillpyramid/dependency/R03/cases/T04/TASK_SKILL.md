# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals grouped by period and reporting line from a base worksheet, adhering to resource constraints.

## Possible Strategies
1. Expand store and period groups to materialize keys
2. Attach dictionary and index accounts for mapping
3. Map source rows to reporting lines
4. Aggregate mapped data by period-store-reporting line
5. Verify resource sufficiency and publish when complete

## Retrieved Lessons
- Store group expansion (expand_store) is foundational for key materialization (dependency-r03-r01)
- Map_lines requires a dependency chain: load_dictionary → index_accounts → map_lines (dependency-r03-r06)
- Period group expansion (expand_period) is required when period keys are explicitly needed (dependency-r03-r18)
- Publication should only occur when required output (store_totals) is fully materialized (dependency-r03-r20)
- Index accounts and expand period before mapping lines to ensure prerequisite data availability (dependency-r03-r05)

## Execution Checklist
1. [Inspect] Confirm base_worksheet is available and no prior operations have been performed
2. [Expand Store] Apply `expand_store` to materialize store keys (consumes 1 work unit)
3. [Expand Period] Apply `expand_period` to materialize period keys (consumes 1 work unit)
4. [Load Dictionary] Apply `load_dictionary` to attach account dictionary (consumes 1 work unit)
5. [Index Accounts] Apply `index_accounts` to link source accounts to supplier keys (consumes 1 work unit)
6. [Map Lines] Apply `map_lines` to assign reporting lines to postings (consumes 1 work unit)
7. [Aggregate] Apply `aggregate` with grouping keys (period, store, reporting line) to produce store_totals (consumes 1 work unit)
8. [Publish] Submit worksheet when store_totals is available in available_outputs (consumes 0 work units)

## Cautions
- Single-use operations will void the order if applied out of sequence or with missing prerequisites
- Work unit exhaustion (7 units available) may prevent completing all steps
- Expansion operations only affect outermost groups - ensure no nested groups block access
- Publication must occur exactly when store_totals is complete, not before
- If source_rows are missing, verify via [inspect] before proceeding to map_lines

Current observations and environment feedback always override this skill.