# Supplier Check Applicability Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) apply to a supplier application based on its profile attributes and submit a compliance report  

## Possible Strategies  
1. Map each check to its required attributes using the fixed policy  
2. Execute inspections for applicable checks in any order  
3. Aggregate findings and make final approval decision  

## Retrieved Lessons  
- From **supplier-review-check-applicability-policy**: Checks are Boolean functions of up to two attributes, independent of IDs or material quality  
- From **multi-select-pr01-r11**: Data access "none" may affect data processing terms check (E)  
- From **multi-select-pr01-r17**: Settlement channel "platform" requires platform payment authorization check (D)  
- From **multi-select-pr01-r02**: Check A applies when `settlement_region` is "domestic" (as observed in R17)  

## Execution Checklist  
1. **Identify applicable checks based on profile attributes**:  
   - **Check A (Entity identity)**: Apply when `settlement_region` is **domestic** (R17).  
   - **Check D (Platform payment authorization)**: Apply when `settlement_channel` is **platform** (R02, R17).  
   - **Check F (Onsite staff credentials)**: Apply when `onsite_service` is **true** (R04, R17).  
   - **Other checks (B, C, E)**: Not applicable for current attributes (`data_access = none`, `supplier_tier = standard`, `settlement_channel = platform`, `settlement_region = domestic`).  

2. **For each applicable check**:  
   - Call `inspect(application_id, check_id)` for **A**, **D**, and **F**.  
   - Record `finding` and `evidence_id` from each inspection.  

3. **Submit report**:  
   - Include findings for **A**, **D**, and **F**.  
   - Use `decision = approve` if all findings are **consistent**; otherwise, use `request_changes`.  
   - Reserve one call for final submission.  

## Cautions  
- Never assume check applicability based on check name alone (e.g., Check A is not automatically required for data access).  
- Always use the exact attributes provided in the application profile (e.g., `settlement_region = domestic` triggers Check A).  
- Must complete all applicable checks even if defects are found.  
- The 12-call budget includes both inspections and submission.  

Current observations and environment feedback always override this skill.