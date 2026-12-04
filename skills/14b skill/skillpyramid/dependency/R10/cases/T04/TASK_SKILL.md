# Store Close Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-worksheet-aggregation: Deliver `store_totals` by grouping postings per period, store, and reporting line.

## Possible Strategies
1. Expand store/period groups to unlock data
2. Map postings to reporting lines
3. Aggregate by grouping keys (period, store, reporting line)
4. Publish when `store_totals` is available

## Retrieved Lessons
- **dependency-r10-r07**: Store totals require mapping lines first, then aggregation
- **dependency-r10-r13**: Expansion operations require prerequisite checks
- **dependency-r10-r05**: Account index reuse enables mapping workflow

## Execution Checklist
1. Confirm `dictionary_attached` exists (load if missing)
2. Expand store and period groups (`expand_store`, `expand_period`)
3. Expand account group (`expand_account`) to unlock `source_rows`
4. Reuse `index-accounts-for-account-index` to generate `account_index`
5. Apply `map_lines` to assign reporting lines, producing `mapped_rows`
6. Apply `aggregate` with grouping keys: period, store, reporting line
7. Use `publish` when `store_totals` is available

## Cautions
- Verify work_units before aggregation (costs 1 unit)
- Avoid redundant expansions (e.g., `expand_store` may not need prior steps)
- Ensure all three grouping keys (period, store, reporting line) are included in final aggregation
- `expand_account` may fail without `account_index` or `source_rows`
- Publication requires `store_totals` to be present in available_outputs

Current observations and environment feedback always override this skill.