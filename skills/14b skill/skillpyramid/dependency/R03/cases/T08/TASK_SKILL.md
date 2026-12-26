# Year-End Adjustment Aggregation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Financial-worksheet-aggregation: Generate `store_totals` with one signed total per period-store-reporting line combination, preserving year-end adjustment entries.  

## Possible Strategies  
1. **Group Expansion**: Use `expand_account`, `expand_period`, and `expand_store` if required to unlock `source_rows` (already available in starting_stock).  
2. **Mapping**: Apply `map_lines` to assign reporting lines to source rows (required for aggregation).  
3. **Aggregation**: Use `aggregate` to compute totals by period, store, and reporting line.  
4. **Publish**: Submit when `store_totals` meets deliverable criteria.  

## Retrieved Lessons  
- **dependency-r03-r05**: Sequence `index_accounts` → `expand_period` → `map_lines` → `publish` is valid for deliverables requiring `mapped_rows`.  
- **data-preparation-mapping-workflow**: Expansions and mapping must precede aggregation.  
- **dependency-r03-r20**: `expand_period` unlocks `source_rows`, but they are already present in starting_stock.  

## Execution Checklist  
1. **Inspect** available outputs to confirm `source_rows` are present (already in starting_stock).  
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source rows (produces `mapped_rows`).  
3. **Aggregate**: Use `aggregate` with grouping keys `period`, `store`, and `reporting_line` to generate `store_totals`.  
4. **Publish**: Submit via `publish` when `store_totals` matches deliverable requirements (one signed total per combination, year-end adjustments preserved).  

## Cautions  
- Avoid reusing already-performed operations (e.g., `expand_account` if `account_expanded` is in starting_stock).  
- Work units (4 available) must cover essential steps: `map_lines` (1), `aggregate` (1), and `publish` (0).  
- Year-end adjustment entries must remain separate with equal signed amounts during aggregation.  
- Publication requires exact `store_totals` format (no extra fields, correct grouping).  

Current observations and environment feedback always override this skill.