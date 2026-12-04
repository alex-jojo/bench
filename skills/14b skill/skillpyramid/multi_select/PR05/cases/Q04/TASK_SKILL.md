# Supplier Application Review: Conditional Check Evaluation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Evaluate supplier application checks (A-F) based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a report with findings.  

## Possible Strategies  
1. **Attribute-based check selection**: Use public attributes to determine which checks are required.  
2. **Inspect all applicable checks**: Use `inspect(application_id, check_id)` for each applicable check.  
3. **Submit report**: Use `submit_report(application_id, report)` with findings and decision logic.  

## Retrieved Lessons  
- **supplier-application-review-policy-attribute-based**: Checks are conditionally required based on up to two public attributes.  
- **multi-select-pr05-r02**: Check A applies when `data_access = personal`; Check B applies when `supplier_tier = premium` (unconfirmed for standard).  
- **multi-select-pr05-r18**: Check B applies when `supplier_tier = standard`; Check D applies when `settlement_channel = platform`.  

## Execution Checklist  
1. **Identify public attributes**:  
   - `settlement_region`: overseas  
   - `settlement_channel`: direct  
   - `data_access`: personal  
   - `onsite_service`: false  
   - `supplier_tier`: standard  

2. **Determine applicable checks**:  
   - **Check A (Entity identity)**: Required when `data_access = personal` (from multi-select-pr05-r02).  
   - **Check B (Account ownership)**: Required when `supplier_tier = standard` (from multi-select-pr05-r18).  
   - **Check C (Direct settlement documents)**: Required when `settlement_channel = direct` (from multi-select-pr05-r02).  
   - **Check D (Platform payment authorization)**: Not required (`settlement_channel ≠ platform`).  
   - **Check E (Data processing terms)**: Required when `data_access = personal` (from multi-select-pr05-r02).  
   - **Check F (Onsite staff credentials)**: Not required (`onsite_service = false`).  

3. **Inspect applicable checks**:  
   - Call `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "C")`, and `inspect("P1", "E")`.  

4. **Compile findings**:  
   - Use returned `finding` and `evidence_id` for each check.  
   - Example: If Check C returns `direct_settlement_material_invalid`, mark it as defective.  

5. **Submit report**:  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" or "request_changes" })`.  
   - **Approve** if all findings are `consistent`.  
   - **Request changes** if any finding is defective (e.g., `data_terms_missing`, `direct_settlement_material_invalid`).  

## Cautions  
- **Check B**: Unresolved dependency on `supplier_tier = standard` (only one example in multi-select-pr05-r18).  
- **Check A**: Provisional rule based on `data_access = personal` (no evidence for `none` or `anonymous`).  
- **Budget**: Use at most 12 calls (inspect ×4 + submit = 5 calls).  
- **Defective material**: Always inspect even if material is defective (reward 1 for inspection).  

Current observations and environment feedback always override this skill.