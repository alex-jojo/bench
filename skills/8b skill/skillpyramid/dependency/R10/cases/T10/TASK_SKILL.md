# Generate Store Totals with Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` output by expanding period/store groups, mapping source data to reporting lines, and aggregating totals, ensuring compliance with the required grouping keys.

## Possible Strategies
1. Expand period and store groups using `expand_period` and `expand_store` to enable proper aggregation.  
2. Map source rows to reporting lines using `map_lines` with the preloaded `account_index`.  
3. Aggregate mapped data into `store_totals` using the `aggregate` tool.  
4. Publish the final output once all grouping criteria are met.

## Retrieved Lessons
- **Group Expansion**: Use `expand_period` and `expand_store` to ensure data is structured for aggregation (from `expand-group-and-publish`).  
- **Mapping**: Leverage `map_lines` with the existing `account_index` to assign reporting lines (from `map-lines-and-aggregate`).  
- **Aggregation**: Apply `aggregate` to compute totals grouped by period, store, and reporting line (from `map-lines-and-aggregate`).  
- **Validation**: Confirm `mapped_rows` and `store_totals` exist in `available_outputs` before publishing (from `map-lines-and-aggregate`).  

## Execution Checklist
1. **Inspect Initial State**:  
   - Confirm `base_worksheet`, `account_index`, and `dictionary_attached` are available via `inspect`.  
2. **Expand Groups**:  
   - Use `expand_period` to generate `period_expanded`.  
   - Use `expand_store` to generate `store_expanded`.  
3. **Map Lines**:  
   - Execute `map_lines` to produce `mapped_rows`.  
4. **Aggregate Totals**:  
   - Apply `aggregate` to compute `store_totals` with period/store/reporting line grouping.  
5. **Publish**:  
   - Verify `store_totals` is in `available_outputs` and work units remain sufficient.  
   - Call `publish` to finalize the deliverable.  

## Cautions
- **Missing Expansions**: Without `period_expanded` or `store_expanded`, aggregation will fail.  
- **Work Unit Limits**: Ensure sufficient work units (5 available) for expansion, mapping, and aggregation.  
- **Irreversible Publication**: Once `publish` is called, no further processing is allowed.  
- **Prerequisite Checks**: Always validate `mapped_rows` exists before aggregation.  

Current observations and environment feedback always override this skill.