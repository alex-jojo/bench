# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data aggregation to deliver `store_totals` with grouping by period, store, and reporting line.

## Possible Strategies
1. Expand account group if source_rows are missing (required for mapping)
2. Load account dictionary to enable reporting line mapping
3. Map source rows to reporting lines
4. Aggregate mapped rows into store totals
5. Publish when store_totals is complete

## Retrieved Lessons
- From dependency-r09-r07: When `store_expanded` is in starting_stock, avoid redundant expansions. Use `load_dictionary → map_lines → aggregate` sequence to minimize calls.
- From dependency-r09-r06: Ensure dictionary is attached before mapping operations.
- From group-expansion-data-processing-workflow: Verify prerequisite outputs (source_rows, dictionary) before mapping/aggregation.

## Execution Checklist
1. **Check for source_rows**: If missing, call `expand_account` to generate `account_expanded` (this unlocks source_rows)
2. **Load account dictionary**: Use `load_dictionary` to attach reference data
3. **Map source rows**: Apply `map_lines` to assign reporting lines, generating `mapped_rows`
4. **Aggregate results**: Use `aggregate` to produce `store_totals` by period/store/reporting line
5. **Publish deliverable**: Confirm `store_totals` exists and call `publish`

## Cautions
- Avoid expanding period/store groups unless required by deliverable (starting_stock already contains `store_expanded`)
- Aggregation requires `mapped_rows` as input - ensure this is generated before attempting
- Work units are limited (6 available) - prioritize essential operations
- Do not call `expand_account` if `source_rows` are already available (check via inspection)
- Publication must occur exactly when `store_totals` is complete to avoid voiding the candidate

Current observations and environment feedback always override this skill.