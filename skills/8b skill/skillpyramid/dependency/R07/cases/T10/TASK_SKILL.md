# Store Totals Workflow for Financial Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output by period, store, and reporting line using sequential processing of group expansions, line mapping, and aggregation while preserving resource constraints.

## Possible Strategies
1. Expand required groups (account, period, store) to unlock source data
2. Map lines to assign reporting details using existing account_index
3. Aggregate mapped rows to produce store_totals
4. Validate output format before publication

## Retrieved Lessons
- **dependency-r07-r07**: Sequential processing requires index_accounts → map_lines → aggregate
- **dependency-r07-r04**: Pre-attached dictionary allows direct index generation
- **dependency-r07-r20**: Group expansion unlocks source_rows for mapping

## Execution Checklist
1. **Check prerequisites**: Confirm `account_index` and `dictionary_attached` are available (already in starting_stock)
2. **Expand groups**: 
   - Use `expand_account` to produce `account_expanded`
   - Use `expand_period` to produce `period_expanded`
   - Use `expand_store` to produce `store_expanded`
3. **Map lines**: 
   - Apply `map_lines` to create `mapped_rows` using existing `account_index`
4. **Aggregate totals**: 
   - Use `aggregate` to generate `store_totals` from `mapped_rows`
5. **Validate output**: 
   - Inspect worksheet to confirm `store_totals` matches target format
6. **Publish**: 
   - Use `publish` when worksheet meets delivery requirements

## Cautions
- Missing group expansions (e.g., `account_expanded`) will void processing
- Work units are limited (5 available); optimize by avoiding redundant steps
- Publication requires exact `store_totals` format with period/store/reporting line grouping
- Do not skip `expand_*` operations as they unlock critical source data

Current observations and environment feedback always override this skill.