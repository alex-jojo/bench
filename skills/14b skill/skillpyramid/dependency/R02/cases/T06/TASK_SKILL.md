# Store Close Aggregation Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Hierarchical data aggregation to deliver `store_totals` with dimensions for period, store, and reporting line.  

## Possible Strategies  
1. Expand nested groups (store and account) to unlock source data  
2. Index accounts using the attached dictionary  
3. Map source rows to reporting lines  
4. Aggregate results by period-store-line triplet  
5. Verify resource constraints before final publication  

## Retrieved Lessons  
- **hierarchical-data-processing-workflow**: Sequential expansion (store → account) and mapping prerequisites for aggregation  
- **dependency-r02-r06**: Mapping lines requires `dictionary_attached` and `account_index` as prerequisites  
- **dependency-r02-r10**: Store expansion must precede account expansion to unlock source rows for mapping  

## Execution Checklist  
1. **Verify prerequisites**:  
   - Confirm `period_expanded` is available (already present in starting_stock)  
   - Check if `dictionary_attached` exists (execute `load_dictionary` if missing)  
   - Ensure `store_expanded` is available (execute `expand_store` if missing)  
   - Ensure `account_expanded` is available (execute `expand_account` if missing)  

2. **Index accounts**:  
   - Execute `index_accounts` to produce `account_index` (requires `dictionary_attached`)  

3. **Map source rows**:  
   - Execute `map_lines` to produce `mapped_rows` (requires `source_rows` from `account_expanded`)  

4. **Aggregate results**:  
   - Execute `aggregate` to produce `store_totals` (requires `mapped_rows`)  

5. **Publish**:  
   - Confirm `store_totals` is available and work_units ≥ 1  
   - Execute `publish` to submit the worksheet  

## Cautions  
- **Single-use operations**: Reapplying `expand_store`, `expand_account`, or `map_lines` after their outputs exist will void the candidate  
- **Resource constraints**: Aggregation consumes 1 work unit; ensure `work_units ≥ 1` before executing `aggregate`  
- **Prerequisite validation**: `map_lines` requires `source_rows` (from `account_expanded`), which may require `expand_account` if missing  

Current observations and environment feedback always override this skill.