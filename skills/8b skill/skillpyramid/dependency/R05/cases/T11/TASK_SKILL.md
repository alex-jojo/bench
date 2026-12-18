# Generate Source Rows from Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with its period, store, source account, and signed amount by expanding necessary groups and publishing source_rows.

## Possible Strategies
1. Load account dictionary to enable mapping and group expansions
2. Expand period and store groups for data access
3. Publish source_rows directly from expanded groups

## Retrieved Lessons
- **expand-groups-for-source-rows**: Requires dictionary attachment before group expansions
- **dependency-r05-r10**: Mapping requires dictionary and expanded groups
- **dependency-r05-r01**: Dictionary attachment enables downstream operations

## Execution Checklist
1. **Check dictionary status**: Use `inspect` to confirm `dictionary_attached` is in `available_outputs`  
   - If missing, call `load_dictionary` (costs 1 call, 0 work units)  
   - Verify `dictionary_attached` appears in `available_outputs` after execution  

2. **Expand period group**: Call `expand_period` (costs 1 call, 1 work unit)  
   - Confirm `period_expanded` appears in `available_outputs`  

3. **Expand store group**: Call `expand_store` (costs 1 call, 1 work unit)  
   - Confirm `store_expanded` appears in `available_outputs`  

4. **Publish source_rows**: Call `publish` (costs 1 call, 0 work units)  
   - Validate `source_rows` is accessible via expanded groups  
   - Ensure remaining calls (4) and work units (2) are sufficient  

## Cautions
- **Work unit limit**: Expanding period/store groups consumes 2 work units total  
- **Call limit**: 4 calls maximum (1 for dictionary + 3 for expansions/publish)  
- **Prerequisite order**: Dictionary must be attached before group expansions  
- **Redundancy risk**: Avoid reapplying `load_dictionary` if already performed  
- **Validation**: Always inspect `available_outputs` before critical operations  

Current observations and environment feedback always override this skill.