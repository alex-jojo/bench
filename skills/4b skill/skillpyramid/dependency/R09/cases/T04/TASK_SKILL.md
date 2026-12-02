# Ledger Close: Period-Store Aggregate

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and store by expanding data groups, mapping lines, and aggregating.

## Possible Strategies
1. Expand period and store groups to materialize data structure
2. Map reporting lines to source postings
3. Aggregate data to produce store totals
4. Publish when deliverable is met

## Retrieved Lessons
- **Data Expansion First**: Expand period/store groups before mapping/aggregate (dependency-r09-r03)
- **Dictionary Attachment**: Load dictionary before mapping (dependency-r09-r07)
- **Single-Use Processing**: Avoid reapplying operations that have already been performed (dependency-r09-r15)

## Execution Checklist
1. **Expand Period Group**  
   - Use `expand_period` to open period group (required for period-based aggregation)

2. **Expand Store Group**  
   - Use `expand_store` to open store group (required for store-based aggregation)

3. **Load Dictionary**  
   - Use `load_dictionary` to attach account dictionary (required for mapping lines)

4. **Map Reporting Lines**  
   - Use `map_lines` to assign reporting lines to source postings  
   - **Prerequisite Check**: Ensure `source_rows` is available (confirmed in base worksheet)

5. **Aggregate Data**  
   - Use `aggregate` to produce store totals with period/store/reporting line grouping

6. **Publish**  
   - Use `publish` when `store_totals` is materialized and prerequisites are met

## Cautions
- **Prerequisite Check**: `map_lines` requires `source_rows` (confirmed in base worksheet)
- **Single-Use Processing**: Avoid reapplying operations that have already been performed
- **Order Dependency**: Aggregate must follow mapping/ expansion steps
- **Resource Constraints**: Use work units efficiently (7 available, 5 remaining at failure)

Current observations and environment feedback always override this skill.