# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-aggregation task to produce store_totals with one signed total per period/store/reporting line combination, preserving year-end adjustment entries as separate records.

## Possible Strategies
1. Validate source_rows availability for mapping operations
2. Execute map_lines to assign reporting lines to postings
3. Aggregate by period, store, and reporting line using the `aggregate` tool
4. Confirm store_totals meets deliverable requirements with preserved adjustments

## Retrieved Lessons
- **dependency-r10-r07**: Confirmed that index_accounts → map_lines → aggregate sequence is required for store totals when account_index and mapped_rows are not preloaded
- **inspect-and-validate-prerequisites**: Must validate prerequisites before each operation to avoid voiding the candidate
- **dependency-r10-r10**: Confirmed source_rows is a prerequisite for map_lines operations

## Execution Checklist
1. [inspect] Confirm worksheet state and available outputs
2. [inspect-and-validate-prerequisites] Ensure source_rows is available before executing map_lines
3. Execute `map_lines` to generate mapped_rows (assigns reporting lines to postings)
4. [inspect-and-validate-prerequisites] Verify mapped_rows is available before aggregation
5. Execute `aggregate` with grouping keys: period, store, reporting line
6. [inspect] Confirm store_totals contains one signed total per combination
7. Execute `publish` when deliverable requirements are met

## Cautions
- Ensure map_lines completes successfully before aggregation
- Verify year-end adjustment entries remain as separate records in final totals
- Monitor work unit consumption (4 units available) to avoid exceeding limits
- Do not skip prerequisite validation steps which could void the candidate
- Confirm store_totals output matches the required deliverable format

Current observations and environment feedback always override this skill.