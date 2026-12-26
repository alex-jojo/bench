# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation with grouping keys (period, store, reporting line) while preserving year-end adjustment entries as separate entries with equal signed amounts.

## Possible Strategies
1. Load account dictionary to enable valid mappings
2. Index accounts to link source data to supplier records
3. Map source rows to reporting lines
4. Aggregate using grouping keys to produce store_totals
5. Publish when required output is complete

## Retrieved Lessons
- From *group-expansion-for-key-materialization*: Group expansions (account/period/store) are prerequisites for downstream operations, but these are already present in starting_stock
- From *dependency-r09-r08*: Account expansion unlocks source_rows, which are already available in starting_stock
- From *dependency-r09-r06*: Sequence of index_accounts → load_dictionary → map_lines is required for reporting-line mapping
- From *dependency-r09-r10*: Dictionary attachment must precede mapping operations

## Execution Checklist
1. [Check] Confirm account_index is missing (initially_missing_outputs)
2. [Check] Confirm dictionary_attached is missing (initially_missing_outputs)
3. [Action] Apply load_dictionary to attach account dictionary
4. [Action] Apply index_accounts to build account-to-record mapping
5. [Check] Verify source_rows is available in starting_stock
6. [Action] Apply map_lines to produce mapped_rows
7. [Check] Confirm mapped_rows is available
8. [Action] Apply aggregate with grouping keys (period, store, reporting line)
9. [Check] Confirm store_totals is available
10. [Action] Apply publish to complete the order

## Cautions
- Must preserve adjustment entries as separate entries with equal signed amounts during aggregation
- Cannot reapply operations already present in starting_stock (e.g., account_expanded)
- Resource constraints: 4 work units available (used by load, index, map, aggregate)
- Must avoid redundant expansions since group keys are already materialized
- Verify adjustment entries remain intact in final store_totals output

Current observations and environment feedback always override this skill.