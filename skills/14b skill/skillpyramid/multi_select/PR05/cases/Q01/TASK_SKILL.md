# Supplier Application Review: Conditional Check Execution  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier applications using conditional attribute-based checks (A-F) and submit a report with findings.  

## Possible Strategies  
1. **Attribute Mapping**: Use public attributes (`settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.  
2. **Conditional Inspection**: Inspect checks only when their conditions are met (e.g., Check D for `platform` channel).  
3. **Report Compilation**: Aggregate findings and decide `approve` or `request_changes` based on consistency.  

## Retrieved Lessons  
- **supplier-application-review-policy-attribute-based**: Checks are conditionally required based on up to two attributes.  
- **multi-select-pr05-r02**: Check E applies for `data_access = anonymous`, Check D for `platform` channel.  
- **multi-select-pr05-r18**: Check B applies for `supplier_tier = standard`, Check A for `data_access ≠ none`.  

## Execution Checklist  
1. **Identify Attributes**:  
   - `settlement_channel = platform`  
   - `data_access = anonymous`  
   - `onsite_service = true`  
   - `supplier_tier = standard`  

2. **Select Applicable Checks**:  
   - **Check A**: `data_access ≠ none` → Required (anonymous).  
   - **Check B**: `supplier_tier = standard` → Required (per R18).  
   - **Check D**: `settlement_channel = platform` → Required.  
   - **Check E**: `data_access = anonymous` → Required.  
   - **Check F**: `onsite_service = true` → Required.  

3. **Inspect Checks**:  
   - Use `inspect(application_id, check_id)` for A, B, D, E, F.  
   - Record `finding` and `evidence_id` for each.  

4. **Submit Report**:  
   - Include all applicable checks with findings.  
   - Use `approve` if all findings are `consistent`; `request_changes` if any are defective.  

## Cautions  
- **Check B**: Dependency on `supplier_tier` is provisional (tested only for `standard`).  
- **Check A**: No explicit attribute dependency, but required for non-`none` data access.  
- **Defective Material**: Even if a check is inapplicable, inspect if material defects are noted.  

Current observations and environment feedback always override this skill.