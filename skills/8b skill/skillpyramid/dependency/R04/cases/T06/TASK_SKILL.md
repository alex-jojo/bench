# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period, store, and reporting line by expanding required groups, mapping data with a dictionary, and aggregating results.

## Possible Strategies
1. Verify `store_expanded` is available from `starting_stock`  
2. Expand `period` group to create `period_expanded`  
3. Load account dictionary to create `dictionary_attached`  
4. Map source rows to reporting lines using `map_lines`  
5. Aggregate data into `store_totals` with period/store/reporting line grouping  
6. Publish `store_totals` when all prerequisites are met  

## Retrieved Lessons
- **expand-group**: Use `expand_period` to unlock source rows for mapping  
- **dependency-r04-r10**: Load dictionary before mapping to ensure proper line assignment  
- **dependency-r04-r07**: Aggregate only after complete group expansions and dictionary attachment  

## Execution Checklist
1. **Verify prerequisites**:  
   - Confirm `store_expanded` exists in `available_outputs`  
   - Check `base_worksheet` and `store_expanded` are present  

2. **Expand period group**:  
   - Use `expand_period` to create `period_expanded`  
   - Verify `period_expanded` appears in `available_outputs`  

3. **Load dictionary**:  
   - Execute `load_dictionary` to attach account dictionary  
   - Confirm `dictionary_attached` is in `available_outputs`  

4. **Map lines**:  
   - Run `map_lines` with `source_rows` (unlocked by `period_expanded`)  
   - Validate `mapped_rows` appears in `available_outputs`  

5. **Aggregate totals**:  
   - Apply `aggregate` to generate `store_totals` with grouping keys:  
     - Period (from `period_expanded`)  
     - Store (from `store_expanded`)  
     - Reporting line (from `mapped_rows`)  

6. **Publish results**:  
   - Execute `publish` when `store_totals` contains signed totals for all grouping combinations  
   - Ensure remaining `work_units` > 0 before final publication  

## Cautions
- **Group expansion order**: Period expansion must precede mapping due to source row dependency  
- **Dictionary dependency**: Mapping fails without `dictionary_attached`  
- **Aggregation readiness**: Only perform aggregation after all grouping expansions are complete  
- **Work unit monitoring**: Reserve at least 1 work unit for final publication  

Current observations and environment feedback always override this skill.