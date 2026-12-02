# Store Close Aggregation Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Financial-data-aggregation: Deliver store_totals with one signed total per period, store, and reporting line.  

## Possible Strategies  
1. Expand account/period/store groups to expose source data  
2. Reuse index-accounts-map-lines workflow to generate mapped_rows  
3. Aggregate by period/store/reporting-line using supplier-provided worksheet  
4. Publish final store_totals output  

## Retrieved Lessons  
- **dependency-r02-r08**: Expanding groups (period → store → account) enables source_rows without redundant processing  
- **dependency-r02-r07**: Reusing index-accounts-map-lines → aggregate sequence produces store_totals optimally  
- **dependency-r02-r05**: Expand_account must precede mapping to ensure source_rows availability  

## Execution Checklist  
1. **Verify prerequisites**:  
   - Confirm base_worksheet is present in starting_stock  
   - Check available_outputs for dictionary_attached (required for mapping)  

2. **Expand groups in order**:  
   - Apply `expand_account` to expose source_rows (prerequisite for mapping)  
   - Apply `expand_period` and `expand_store` if needed to complete grouping keys  

3. **Reuse index-accounts-map-lines workflow**:  
   - Ensure no prior index_accounts or map_lines operations exist  
   - Confirm dictionary_attached is available (load if missing via load_dictionary)  
   - Apply index_accounts → map_lines sequence (via reuse) to produce mapped_rows  

4. **Aggregate mapped data**:  
   - Apply `aggregate` with grouping keys: period, store, reporting line  
   - Verify store_totals appears in available_outputs  

5. **Finalize**:  
   - Apply `publish` when store_totals matches required output format  
   - Confirm no remaining work_units are consumed unnecessarily  

## Cautions  
- Must preserve operation order: expanding groups → mapping → aggregation  
- Work units (7 available) constrain processing depth; avoid redundant expansions  
- Publication requires exact store_totals format match (period/store/reporting-line dimensions)  
- Expansions only affect outermost groups; avoid nested operations  
- Reusing index-accounts-map-lines requires clean state (no prior mapping/indexing)  

Current observations and environment feedback always override this skill.