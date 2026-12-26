# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing-aggregation: Generate store_totals with one signed total per period/store/reporting line while preserving year-end adjustments

## Possible Strategies
1. Verify source_rows availability for mapping
2. Execute map_lines if required output missing
3. Confirm period/store expansions are complete
4. Apply aggregation with proper grouping keys
5. Validate output meets deliverable requirements
6. Execute publish when store_totals is available

## Retrieved Lessons
- **dependency-r03-r01**: Store expansion with account index reuse (requires dictionary_attached)
- **dependency-r03-r06**: map_lines dependency chain for reporting-line assignment (load_dictionary → index_accounts → map_lines)
- **dependency-r03-r20**: Publish when required output is available (store_totals)

## Execution Checklist
1. [Check] Confirm dictionary_attached is present (via load_dictionary if missing)
2. [Check] Confirm account_index is present (via index_accounts if missing)
3. [Check] Confirm mapped_rows is present (via map_lines if missing)
4. [Action] Apply aggregate with grouping keys: period, store, reporting_line
5. [Verify] Confirm store_totals appears in available_outputs
6. [Action] Execute publish when store_totals is available

## Cautions
- Year-end adjustments must remain unaggregated (ensure they are not merged in grouping)
- Avoid redundant expansions of already available groups (store_expanded, period_expanded already in starting_stock)
- Monitor work_units (4 available) and remaining_calls (6) constraints
- Ensure mapping precedes aggregation (mapped_rows must be present before aggregate)
- If dictionary_attached is missing, load_dictionary must be executed first

Current observations and environment feedback always override this skill.