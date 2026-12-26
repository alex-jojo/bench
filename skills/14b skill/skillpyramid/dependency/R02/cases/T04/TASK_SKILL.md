# Hierarchical Data Aggregation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data aggregation workflow to produce store-level reporting totals with period and reporting line dimensions  

## Possible Strategies  
1. Expand period, store, and account groups sequentially  
2. Map original postings to reporting lines  
3. Aggregate by period/store/reporting-line dimensions using available tools  

## Retrieved Lessons  
- **hierarchical-data-processing-workflow**: Sequential expansion-indexing-mapping-aggregation pattern  
- **dependency-r02-r06**: Mapping lines to reporting-line outputs requires `mapped_rows` prerequisite  
- **dependency-r02-r10**: Reporting line assignment workflow depends on expanded groups  

## Execution Checklist  
1. **Check missing expansions**:  
   - If `period_expanded` is missing, apply `expand_period`.  
   - If `store_expanded` is missing, apply `expand_store`.  
   - If `account_expanded` is missing, apply `expand_account`.  

2. **Load account dictionary**:  
   - If `dictionary_attached` is missing, apply `load_dictionary`.  

3. **Index accounts**:  
   - Apply `index_accounts` (requires `dictionary_attached`).  

4. **Ensure source rows**:  
   - If `source_rows` is missing, apply `expand_account` (already done in Step 1).  

5. **Map lines**:  
   - Apply `map_lines` (requires `source_rows` and `account_index`).  

6. **Aggregate**:  
   - Apply `aggregate` with grouping keys: `period`, `store`, `reporting_line`.  

7. **Publish**:  
   - Confirm `store_totals` is present and matches deliverable requirements.  
   - Apply `publish` to submit the worksheet.  

## Cautions  
- **Single-use operations**: Each tool (e.g., `expand_store`, `map_lines`) can only be applied once. Reapplying voids the candidate.  
- **Order dependency**: Aggregation (`aggregate`) requires `mapped_rows` and expanded groups (`period_expanded`, `store_expanded`).  
- **Resource constraints**: 7 work units available; prioritize critical steps (e.g., avoid redundant inspections).  
- **Void risk**: Applying operations with missing prerequisites (e.g., `map_lines` without `source_rows`) ends the order.  

Current observations and environment feedback always override this skill.