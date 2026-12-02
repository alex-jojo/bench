# Generate Store Totals for Financial Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period, store, and reporting line by expanding required groups, mapping source data to reporting lines, and aggregating totals.

## Possible Strategies
1. **Expand Groups**: Use `expand_period` and `expand_store` to unlock grouping data for aggregation.
2. **Map Data**: Apply `map_lines` to assign reporting lines using the existing `account_index` and `dictionary_attached`.
3. **Aggregate Totals**: Use `aggregate` to compute `store_totals` by period, store, and reporting line.
4. **Publish**: Submit the final output once validation confirms the required structure.

## Retrieved Lessons
- **Sequential Processing**: `expand_period` → `expand_store` → `map_lines` → `aggregate` ensures prerequisites are met (dependency-r12-r07).
- **Mapping Prerequisites**: `map_lines` requires `account_index` and `dictionary_attached` (already available in starting_stock).
- **Group Expansion**: Expanding `period` and `store` groups is necessary to enable proper aggregation (dependency-r12-r03).

## Execution Checklist
1. **Check Initial State**: Confirm `account_index` and `dictionary_attached` are present (starting_stock includes both).  
2. **Expand Groups**:  
   - Use `expand_period` to generate `period_expanded` (initially missing).  
   - Use `expand_store` to generate `store_expanded` (initially missing).  
3. **Map Data**:  
   - Apply `map_lines` to create `mapped_rows` using `account_index` and `dictionary_attached`.  
4. **Aggregate Totals**:  
   - Use `aggregate` to produce `store_totals` from `mapped_rows`.  
5. **Validate Output**: Ensure `store_totals` contains signed totals per period, store, and reporting line.  
6. **Publish**: Submit the worksheet using `publish` once validation succeeds.  

## Cautions
- **Avoid Redundant Expansions**: Do not expand groups already open (e.g., skip `expand_period` if `period_expanded` is already available).  
- **Order Dependency**: Expanding groups must precede `map_lines`, which must precede `aggregate`.  
- **Work Unit Limits**: Use 5 work units for expansions, mapping, and aggregation.  
- **Prerequisite Checks**: Verify `mapped_rows` exists before `aggregate` to prevent irreversible failures.  
- **No Unnecessary Steps**: Skip `load_dictionary` since `dictionary_attached` is already in starting_stock.  

Current observations and environment feedback always override this skill.