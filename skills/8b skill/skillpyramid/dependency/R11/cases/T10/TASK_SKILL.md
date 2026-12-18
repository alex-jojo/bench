# Generate Store Totals Per Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` grouped by period, store, and reporting line by expanding required groups, mapping lines, and aggregating totals.

## Possible Strategies
1. Expand **period** and **store** groups using direct expansion to enable multi-dimensional grouping.
2. Map original postings to reporting lines using the dictionary and account index.
3. Aggregate totals using the `aggregate` tool to produce `store_totals`.

## Retrieved Lessons
- **direct-group-expansion**: Use `expand_period` and `expand_store` to generate `period_expanded` and `store_expanded` outputs.
- **dependency-r11-r07**: Expand store group first, then index accounts and map lines before aggregation.
- **period-expansion-requirement**: Ensure `period_expanded` is generated via direct-group-expansion for multi-dimensional grouping.

## Execution Checklist
1. **Check for Missing Groups**:  
   - Confirm `period_expanded` and `store_expanded` are available. If not:  
     - Use `expand_period` to generate `period_expanded`.  
     - Use `expand_store` to generate `store_expanded`.  

2. **Map Reporting Lines**:  
   - Ensure `dictionary_attached` and `account_index` are present (from starting stock).  
   - Apply `map_lines` to create `mapped_rows` linking postings to reporting lines.  

3. **Aggregate Totals**:  
   - Use `aggregate` to produce `store_totals` grouped by period, store, and reporting line.  

4. **Publish**:  
   - Verify `store_totals` exists and matches the deliverable requirements.  
   - Execute `publish` to submit the worksheet.  

## Cautions
- **Work Unit Limits**: Only 5 work units are available; avoid unnecessary steps.  
- **Prerequisite Checks**: Missing `period_expanded`, `store_expanded`, or `mapped_rows` voids the candidate.  
- **Group Expansion Order**: Expand period and store groups before mapping to ensure correct grouping logic.  
- **No Redundant Steps**: Avoid expanding account groups or using `index_accounts` unless explicitly required.  

Current observations and environment feedback always override this skill.