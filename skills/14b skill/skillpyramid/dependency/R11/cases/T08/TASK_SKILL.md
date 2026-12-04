# Year-End Adjustment Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` with one signed total per period, store, and reporting line combination while preserving year-end adjustment entries.

## Possible Strategies
1. Reuse index-accounts tool to generate `account_index` if missing
2. Map source rows to reporting lines using `map_lines`
3. Aggregate by period/store/reporting line using `aggregate`
4. Publish final output when store_totals is available

## Retrieved Lessons
- dependency-r11-r07 confirms the sequence: index-accounts → map-lines → aggregate → publish is valid for store totals
- dependency-r11-r05 shows period expansion is necessary for source_rows access
- dependency-r11-r10 validates mapping requires account index and expanded groups

## Execution Checklist
1. [Check] Confirm `dictionary_attached` is in starting_stock (required for index_accounts)
2. [Check] If `account_index` is missing, execute `index_accounts` to create it
3. [Check] Ensure `source_rows` is available (present in starting_stock)
4. Execute `map_lines` to generate `mapped_rows` (requires account_index and source_rows)
5. Execute `aggregate` with grouping keys (period, store, reporting line) to produce `store_totals`
6. [Check] Validate store_totals contains one signed total per required combination
7. [Check] Confirm year-end adjustment entries are preserved with equal signed amounts
8. Execute `publish` when store_totals meets deliverable requirements

## Cautions
- Cannot reuse operations already performed by supplier (check initial observation)
- Aggregation must preserve separate adjustment entries with equal signed amounts
- Must check work units remaining before executing costly operations
- Ensure `dictionary_attached` is present in starting_stock before indexing
- Verify `source_rows` is accessible (may require period expansion if missing)

Current observations and environment feedback always override this skill.