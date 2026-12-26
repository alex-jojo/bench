# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data aggregation to deliver one signed total per period, store, and reporting line while preserving year-end adjustment entries.

## Possible Strategies
1. Load account dictionary to enable indexing
2. Index source accounts to supplier records
3. Map postings to reporting lines using indexed accounts
4. Aggregate mapped data by period/store/reporting line
5. Publish when store_totals is available

## Retrieved Lessons
- From dependency-r07-r05: Indexing accounts is prerequisite for mapping lines
- From hierarchical-data-materialization-workflow: Dictionary attachment is required before indexing
- From dependency-r07-r13: Store expansion prerequisites must be satisfied before mapping

## Execution Checklist
1. Verify dictionary_attached is available (load_dictionary if missing)
2. Confirm account_index exists (index_accounts if missing)
3. Ensure mapped_rows is available (map_lines if missing)
4. Execute aggregate to produce store_totals
5. Validate output contains one signed total per period/store/reporting line combination
6. Publish when all requirements are met

## Cautions
- Avoid reusing single-use operations like index_accounts or map_lines
- Verify year-end adjustment entries remain intact during aggregation
- Do not expand groups (account/period/store) that are already available in starting_stock
- Ensure dictionary is attached before indexing accounts
- Confirm mapped_rows contains proper reporting line assignments before aggregation

Current observations and environment feedback always override this skill.