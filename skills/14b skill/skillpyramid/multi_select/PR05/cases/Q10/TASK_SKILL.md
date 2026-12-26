# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using checks A-F, determine applicability based on public attributes, and submit a report with findings and decisions.  

## Possible Strategies  
1. **Identify public attributes** (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Select applicable checks** using rules from retrieved skills:  
   - **Check A**: Always required (tentative, based on r09/r11).  
   - **Check B**: Required if `data_access = personal` (r11).  
   - **Check C**: Required if `settlement_channel = direct` (r15/r08).  
   - **Check D**: Required if `settlement_channel = platform` (not applicable here).  
   - **Check E**: Required if `data_access = personal` (r11/r15).  
   - **Check F**: Required if `onsite_service = true` (r11/r15).  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and decision.  

## Retrieved Lessons  
- **multi-select-pr05-r11**: Confirmed rules for Checks C, D, E, F based on attributes.  
- **multi-select-pr05-r15**: Check B depends on `supplier_tier` (standard here), Check A on `data_access` (personal here).  
- **multi-select-pr05-r02**: Always inspect A, B unless attributes explicitly exclude them.  

## Execution Checklist  
1. **Identify attributes**:  
   - `settlement_channel = direct`, `data_access = personal`, `onsite_service = true`, `supplier_tier = standard`.  
2. **Select applicable checks**: A, B, C, E, F.  
3. **Inspect each check**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "C")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  
   - Collect `finding` and `evidence_id` for each.  
4. **Compile report**:  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  

## Cautions  
- **Check A/B**: No definitive attribute rules—inspect based on tentative rules.  
- **Check B**: May depend on `supplier_tier` (standard here) or `data_access` (personal here).  
- **Check D**: Not applicable for `settlement_channel = direct`.  
- **Tool calls**: Ensure ≤12 calls (inspect 5 checks + submit_report = 6 calls).  

Current observations and environment feedback always override this skill.