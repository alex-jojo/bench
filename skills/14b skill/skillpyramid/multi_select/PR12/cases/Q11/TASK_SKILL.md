# Supplier Application Review Checker  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by evaluating checks against profile attributes and submitting findings.  

## Possible Strategies  
1. Identify checks applicable based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. Inspect each applicable check using the inspect tool.  
3. Compile findings and decide approval status based on consistency.  

## Retrieved Lessons  
- From **multi-select-pr12-r18**: Check applicability depends on profile attributes, not assumptions.  
- From **multi-select-pr12-r15**: Direct settlement checks (C) apply when `settlement_channel = direct` and `settlement_region = overseas`.  
- From **multi-select-pr12-r07**: Data processing terms (E) are required when `data_access = anonymous` or `personal`.  

## Execution Checklist  
1. **Evaluate profile attributes against check conditions**:  
   - **Check C** applies if `settlement_channel = direct` and `settlement_region = overseas` (both true in this case).  
   - **Check E** applies if `data_access = anonymous` or `personal` (true here).  
   - **Check A** applies if `supplier_tier = standard` (true here).  
   - **Check B** applies if `data_access ≠ none` (true here).  
   - **Check D** applies if `settlement_channel = platform` (false here).  
   - **Check F** applies if `onsite_service = true` (false here).  

2. **For each applicable check (A, B, C, E)**:  
   - Call `inspect(application_id, check_id)` to retrieve findings and evidence IDs.  

3. **Compile findings**:  
   - If any finding is defective (e.g., `direct_settlement_material_invalid`, `data_terms_missing`), use `request_changes`.  
   - Otherwise, use `approve`.  

4. **Submit report**:  
   - Include all applicable checks (A, B, C, E) with their findings and evidence IDs.  

## Cautions  
- Never assume check applicability based on check names alone.  
- Always verify checks against the exact profile attributes.  
- Complete all applicable checks even if defects are found.  
- Use only the `inspect` and `submit_report` tools as defined in the action space.  

Current observations and environment feedback always override this skill.