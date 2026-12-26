# Year-End Adjustment Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings from the year-end adjustment batch while preserving separate entries and their signed amounts. Requires group expansions and account indexing as prerequisites.

## Possible Strategies
1. Verify account_expanded and store_expanded are available (initially missing)
2. Expand missing groups using `expand_account` and `expand_store`
3. Use `map_lines` with `account_index` and `dictionary_attached` to assign reporting lines
4. Confirm `mapped_rows` generation before publishing

## Retrieved Lessons
- **group-expansion-indexing-prerequisites**: Must expand account/store groups when missing
- **dependency-r07-r12**: Ensure dictionary is attached before account indexing
- **dependency-r07-r17**: Mapping requires complete group expansions and account index

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `account_expanded` and `store_expanded` are missing from `available_outputs`  
   - Verify `account_index` and `dictionary_attached` are present in starting_stock  

2. **Expand Groups**:  
   - Execute `expand_account` to produce `account_expanded`  
   - Execute `expand_store` to produce `store_expanded`  

3. **Map Postings**:  
   - Apply `map_lines` using `account_index` and `dictionary_attached`  
   - Confirm `mapped_rows` appears in `available_outputs` via `inspect`  

4. **Finalize**:  
   - Use `publish` when `mapped_rows` is confirmed and work_units (3) remain sufficient  
   - Ensure no aggregation operations interfere with batch preservation  

## Cautions
- **Group Expansion**: Must expand missing groups even if starting_stock suggests completeness  
- **Work Unit Limits**: 3 work_units cover `map_lines` (1) and `publish` (1)  
- **Batch Preservation**: Avoid aggregation until final publication to maintain separate entries  
- **Prerequisite Order**: Cannot skip group expansions if `account_expanded`/`store_expanded` are missing  

Current observations and environment feedback always override this skill.