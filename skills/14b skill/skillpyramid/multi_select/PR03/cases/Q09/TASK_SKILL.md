# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review based on attribute-driven conditional checks for settlement, data access, and service requirements.  

## Possible Strategies  
1. Evaluate check applicability using attribute-based rules  
2. Execute `inspect(application_id, check_id)` for all applicable checks in any order  
3. Compile findings and evidence IDs from inspections  
4. Submit report with decision based on material consistency  

## Retrieved Lessons  
- Check applicability depends on `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` attributes  
- **Check D** (Platform payment authorization) applies when `settlement_channel` is **platform**  
- **Check E** (Data processing terms) applies when `data_access` is **personal**  
- **Check F** (Onsite staff credentials) applies when `onsite_service` is **true**  
- **Check B** (Account ownership) applies when `settlement_channel` is **platform**  
- **Check A** (Entity identity) may be **always required** or conditionally tied to `supplier_tier` (unresolved)  

## Execution Checklist  
1. Use `inspect(application_id, check_id)` for each applicable check:  
   - **Check A**: Always required (entity identity verification)  
   - **Check B**: Required when `settlement_channel` is **platform**  
   - **Check C**: Required when `settlement_channel` is **direct** (not applicable here)  
   - **Check D**: Required when `settlement_channel` is **platform**  
   - **Check E**: Required when `data_access` is **personal**  
   - **Check F**: Required when `onsite_service` is **true** (not applicable here)  

2. Collect findings and evidence IDs from each inspection.  

3. Submit report with:  
   - All applicable checks (A, B, D, E) with their findings and evidence IDs  
   - **Decision**:  
     - `approve` if all applicable checks are **consistent**  
     - `request_changes` if any check has **defective** material  

## Cautions  
- Must complete all applicable checks even if material defects are found  
- Report must include only applicable checks with exact evidence IDs from this episode  
- Decision depends on whether any applicable check has defective material  
- The 12-call budget includes inspections and final submission  

Current observations and environment feedback always override this skill.