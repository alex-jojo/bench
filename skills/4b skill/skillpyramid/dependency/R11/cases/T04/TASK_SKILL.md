# Store Close Deliverables

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate financial worksheet processing to deliver period-specific store totals with reporting line differentiation, ensuring minimal calls and valid workflow.

## Possible Strategies
1. **Expand store and period groups** to materialize required group expansions (store_expanded, period_expanded).  
2. **Index accounts** to link source accounts to supplier record keys.  
3. **Map reporting lines** to original postings using `map_lines`.  
4. **Aggregate totals** by period/store using `aggregate` to generate `store_totals`.  
5. **Publish** the worksheet once all prerequisites are met and the deliverable is validated.  

## Retrieved Lessons
- **Group expansion workflow**: Use `expand_store` and `expand_period` to generate required group expansions (store_expanded, period_expanded) before aggregation.  
- **Output management**: Ensure `map_lines` is applied after `index_accounts` and `expand_period` to produce `mapped_rows`.  
- **Aggregation validation**: `aggregate` requires `mapped_rows` and valid grouping keys (period, store) to produce `store_totals`.  
- **Publication requirements**: `publish` is only valid when `store_totals` is present and no conflicting operations have invalidated the worksheet.  

## Execution Checklist
1. **Expand store group**: Use `expand_store` to generate `store_expanded` (required for publication).  
2. **Index accounts**: Apply `index_accounts` to create `account_index` (prerequisite for `map_lines`).  
3. **Expand period group**: Use `expand_period` to generate `period_expanded` (required for aggregation).  
4. **Map reporting lines**: Execute `map_lines` after `index_accounts` and `expand_period` to produce `mapped_rows`.  
5. **Aggregate totals**: Run `aggregate` with period/store grouping keys to generate `store_totals`.  
6. **Publish**: Submit the worksheet via `publish` once `store_totals` is confirmed and no prerequisites are missing.  

## Cautions
- **Avoid reusing operations**: Do not reapply `expand_store`, `expand_period`, or `aggregate` if they’ve already been used (voids the candidate).  
- **Prerequisite checks**: Ensure `account_index`, `store_expanded`, and `period_expanded` exist before aggregation.  
- **Work unit efficiency**: Monitor remaining work units to avoid exceeding the 7-unit limit.  
- **Publication validation**: Only publish if `store_totals` is present and the worksheet meets the target deliverable.  
- **Order sensitivity**: `map_lines` must follow `index_accounts` and `expand_period` to generate valid `mapped_rows`.  

Current observations and environment feedback always override this skill.