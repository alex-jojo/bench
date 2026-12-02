# Ledger Close: Period-Store-Reporting Line Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process financial worksheets to generate period-specific store totals with reporting line assignments, ensuring compliance with the "Deliver one signed total per period, store and reporting line" target.

## Possible Strategies
1. **Expand Period Group**: Use `expand_period` to materialize period-specific data.
2. **Expand Store Group**: Use `expand_store` to access store-level details.
3. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to source rows.
4. **Aggregate Totals**: Use `aggregate` to produce store-level totals per period/reporting line combination.

## Retrieved Lessons
- **Group Expansion Pattern**: Expand period/store groups first to enable downstream processing (group-expansion-and-publication-pattern).
- **Dictionary & Mapping Flow**: Load dictionary (`dictionary_attached`) and map lines (`map_lines`) before aggregation (dependency-r05-r07).
- **Aggregation Logic**: `aggregate` produces `store_totals` when `dictionary_attached` and `mapped_rows` are present (dependency-r05-r07).

## Execution Checklist
1. **Expand Period Group**  
   - Call `expand_period` to open period group.  
   - Verify `period_expanded` appears in `available_outputs`.  

2. **Expand Store Group**  
   - Call `expand_store` to open store group.  
   - Confirm `store_expanded` is available.  

3. **Map Reporting Lines**  
   - Apply `map_lines` to assign reporting lines.  
   - Check `mapped_rows` is generated.  

4. **Aggregate Totals**  
   - Use `aggregate` to produce `store_totals` for period/store/reporting line combinations.  

5. **Publish Results**  
   - Call `publish` when `store_totals` is present and worksheet meets deliverable criteria.  

## Cautions
- **Single-Use Operations**: Once a tool (e.g., `expand_period`) is applied, it cannot be reused.  
- **Prerequisite Checks**: Ensure `dictionary_attached` and `store_expanded` are available before mapping/aggregation.  
- **No Redundancy**: Avoid re-expanding groups already materialized (e.g., `period_expanded` already present).  
- **Work Unit Limits**: Use 5 work units efficiently (aggregate costs 1, expand_period/store cost 1 each, map_lines cost 1).  

Current observations and environment feedback always override this skill.