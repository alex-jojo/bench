# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform period-store financial aggregation to generate signed totals for delivery, ensuring compliance with group hierarchy dependencies and resource constraints.

## Possible Strategies
1. Expand period and store groups to materialize grouping metadata
2. Map reporting lines to source postings using account indexing
3. Aggregate data by period/store/reporting line combinations
4. Publish results when store_totals meet delivery requirements

## Retrieved Lessons
- Expand period, store, and account groups in sequence (dependency-r02-r03)
- Map lines requires account_expanded and account_index (dependency-r02-r10)
- Aggregate produces store_totals when grouping keys are properly expanded (aggregate tool)
- Publication is valid when required outputs (store_totals) are present (publish tool)

## Execution Checklist
1. **Expand Period Group**  
   - Use `expand_period` to materialize period hierarchy  
   - Verify `period_expanded` is available via `inspect`

2. **Expand Store Group**  
   - Use `expand_store` to materialize store hierarchy  
   - Verify `store_expanded` is available via `inspect`

3. **Map Reporting Lines**  
   - Use `map_lines` to assign reporting lines to postings  
   - Ensure `account_expanded` and `account_index` are available  
   - Verify `mapped_rows` is generated via `inspect`

4. **Aggregate Data**  
   - Use `aggregate` with period/store/reporting line grouping keys  
   - Verify `store_totals` is generated via `inspect`

5. **Publish Results**  
   - Use `publish` when `store_totals` contains period/store/reporting line signatures  
   - Confirm no missing prerequisites (inspect worksheet state)

## Cautions
- Do not reapply `expand_period`, `expand_store`, or `map_lines` after they've been used  
- Ensure expansion order follows group hierarchy dependencies (period → store → account)  
- Verify work units are available before attempting aggregation  
- If `inspect` shows missing outputs, resequence operations or add missing expansions  
- Publication is final - do not attempt to modify worksheet after publishing