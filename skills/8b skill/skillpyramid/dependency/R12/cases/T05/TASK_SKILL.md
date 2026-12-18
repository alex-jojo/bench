# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for reporting-line detail by loading the account dictionary, expanding required groups, and mapping original postings to reporting lines.

## Possible Strategies
1. Load the account dictionary to enable mapping (`load_dictionary`)
2. Expand store and period groups to unlock source data (`expand_store`, `expand_period`)
3. Map original postings to reporting lines using the dictionary context (`map_lines`)
4. Publish the completed worksheet when `mapped_rows` is confirmed

## Retrieved Lessons
- **dependency-r12-r10**: Prioritize dictionary attachment before group expansions and mapping
- **dependency-r12-r17**: Explicitly exclude aggregation tools that produce unrelated outputs
- **dependency-r12-r05**: Validate dictionary attachment via inspection before mapping
- **dependency-r12-r01**: Confirm account expansion is available in starting stock

## Execution Checklist
1. **Check dictionary status**:  
   - If `dictionary_attached` not in `available_outputs`, call `load_dictionary`  
   - Verify `dictionary_attached` appears in `available_outputs` via `inspect`

2. **Expand required groups**:  
   - Call `expand_store` to open store group  
   - Call `expand_period` to open period group  
   - Confirm `store_expanded` and `period_expanded` appear in `available_outputs`

3. **Map postings to lines**:  
   - Call `map_lines` to assign reporting lines to source accounts  
   - Validate `mapped_rows` appears in `available_outputs` via `inspect`

4. **Final verification**:  
   - Confirm `mapped_rows` meets deliverable requirements  
   - Call `publish` to submit worksheet for delivery

## Cautions
- Do not proceed without successful dictionary attachment  
- Ensure all group expansions are completed before mapping  
- Monitor work unit consumption (5 units available)  
- Avoid redundant operations - each tool is single-use  
- Publication fails if `mapped_rows` is not fully validated  

Current observations and environment feedback always override this skill.