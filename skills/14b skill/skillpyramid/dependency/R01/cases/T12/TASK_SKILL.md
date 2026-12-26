# Year-End Adjustment Mapping  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Structured data processing to assign reporting lines to source accounts while preserving year-end adjustment entries.  

## Possible Strategies  
1. Expand account groups to unlock source rows (if not already available).  
2. Use pre-attached dictionary and account index to map source postings to reporting lines.  
3. Validate mapped_rows meets deliverable requirements without unnecessary aggregation.  
4. Publish when target is achieved, respecting resource constraints.  

## Retrieved Lessons  
- **dependency-r01-r05**: Confirms mapping requires `load_dictionary`, `expand_account`, and `map_lines` when `source_rows` are not preloaded. Here, `dictionary_attached` is already in starting_stock, so `load_dictionary` is skipped.  
- **dependency-r01-r08**: Establishes `expand_account` is required to unlock `source_rows` for mapping.  
- **work-order-processing-abstract**: Guides sequential execution while avoiding redundant operations (e.g., skipping `aggregate` since `store_totals` is not required).  

## Execution Checklist  
1. **Verify prerequisites**:  
   - Confirm `dictionary_attached` and `account_index` are in starting_stock (already present).  
   - Check if `source_rows` are available (initially_missing_outputs indicates they are not).  

2. **Expand account group**:  
   - Use `expand_account` to generate `account_expanded` and unlock `source_rows` (required for mapping).  

3. **Map source rows**:  
   - Apply `map_lines` to assign reporting lines, leveraging `dictionary_attached` and `account_index` from starting_stock.  

4. **Validate deliverable**:  
   - Ensure `mapped_rows` is present in available_outputs and matches the required_output specification.  

5. **Publish worksheet**:  
   - Use `publish` when `mapped_rows` satisfies the target, ensuring year-end adjustments are preserved as separate entries.  

## Cautions  
- Do not call `load_dictionary` or `expand_period`/`expand_store` unless required by the deliverable (not needed here).  
- Avoid using work_units on redundant operations (e.g., re-expanding groups).  
- Ensure `map_lines` preserves year-end adjustment entries with equal signed amounts as specified.  

Current observations and environment feedback always override this skill.