# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data aggregation for year-end adjustment batches requiring store-period-reporting line totals with preserved batch entries

## Possible Strategies
1. Load account dictionary to enable mapping
2. Index accounts using expanded account group
3. Map source rows to reporting lines
4. Aggregate by period/store/reporting line
5. Validate output format and publish

## Retrieved Lessons
- From work-order-processing-abstract: Group expansion must precede mapping and aggregation operations
- From dependency-r01-r05: Mapping requires dictionary attachment and source row accessibility
- From dependency-r01-r08: Account expansion is prerequisite for source row availability

## Execution Checklist
1. Confirm dictionary_attached is present (use load_dictionary if missing)
2. Verify account_index is available (run index_accounts if missing)
3. Execute map_lines to produce mapped_rows
4. Apply aggregate with grouping keys: period, store, reporting line
5. Validate store_totals matches delivery requirements
6. Use publish when all prerequisites are satisfied

## Cautions
- Ensure mapping operations preserve year-end adjustment batch integrity
- Verify grouping keys exactly match delivery requirements (period, store, reporting line)
- Monitor work_units consumption (max 4 available)
- Avoid redundant expansions (account_expanded already in starting_stock)
- Confirm store_totals includes separate entries for year-end adjustments

Current observations and environment feedback always override this skill.