# Reporting-Line Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Map original postings to reporting lines by expanding account/store groups, loading dictionaries, and ensuring `mapped_rows` is generated before publication.  

## Possible Strategies  
1. Expand missing groups (account/store) using `expand_group`  
2. Load dictionary to enable mapping  
3. Map lines using `map_lines` with expanded groups  
4. Validate `mapped_rows` before publishing  

## Retrieved Lessons  
- **Group Expansion**: Use `expand_account` and `expand_store` for missing groups (already present in starting stock as `period_expanded`/`store_expanded`).  
- **Dictionary Dependency**: `load_dictionary` is required before `map_lines` (confirmed by `dictionary_attached` in starting stock).  
- **Mapping Prerequisites**: Ensure `account_index` (supplied in starting stock) and expanded groups are available before mapping.  
- **Resource Management**: Use 4 work units and 6 calls efficiently to avoid exhaustion.  

## Execution Checklist  
1. **Verify Starting Stock**:  
   - Confirm `base_worksheet`, `period_expanded`, `store_expanded` are in `available_outputs` via `inspect`.  
   - Check `dictionary_attached` is available (from starting stock).  

2. **Expand Account Group**:  
   - Execute `expand_account` if `account_expanded` is missing.  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.  

3. **Load Dictionary**:  
   - Execute `load_dictionary` to attach account dictionary (already in starting stock).  

4. **Map Lines**:  
   - Execute `map_lines` using `account_index` (from starting stock) and expanded groups.  
   - Confirm `mapped_rows` appears in `available_outputs` via `inspect`.  

5. **Publish**:  
   - Execute `publish` when `mapped_rows` is the sole required output and all prerequisites are met.  

## Cautions  
- **Prerequisite Checks**: Missing `dictionary_attached` or unexpanded groups voids the candidate.  
- **Resource Limits**: 4 work units and 6 calls must not be exceeded.  
- **No Redundancy**: Already expanded groups (`period_expanded`, `store_expanded`) reduce needed steps.  
- **Order Sensitivity**: `map_lines` depends on expanded groups and `account_index` being available.  

Current observations and environment feedback always override this skill.