# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine applicable checks (A-F) for supplier application reviews using public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). Submit a structured report with findings and a decision.  

## Possible Strategies  
1. **Determine applicable checks** using public attribute rules:  
   - **Check C**: Required only if `settlement_channel == "direct"`.  
   - **Check D**: Required if `settlement_channel == "platform"`.  
   - **Check E**: Required if `data_access != "none"`.  
   - **Check F**: Required if `onsite_service == true`.  
   - **Check A/B**: Tentatively required if `data_access == "personal"` (A) or `supplier_tier == "premium"` (B), based on partial evidence.  

2. **Inspect each applicable check** using the `inspect` tool.  

3. **Compile findings** into a report, using `submit_report` with:  
   - `approve` if all applicable checks are "consistent".  
   - `request_changes` if any applicable check has a defective finding (e.g., "subject_identity_mismatch", "data_terms_missing").  

## Retrieved Lessons  
- **multi-select-pr04-r10**: Confirmed that Check D is required for `platform` settlements, Check E for `personal` data access, and Check F for `onsite_service == true`.  
- **multi-select-pr04-r13**: Tentatively applies Check A/B based on `data_access` and `supplier_tier`, though rules are unresolved.  
- **multi-select-pr04-r18**: Highlights that Check A/B may require additional data but are applicable in some cases.  

## Execution Checklist  
1. **Identify public attributes**:  
   - `settlement_channel == "platform"` → Check D applies.  
   - `data_access == "personal"` → Check E applies.  
   - `onsite_service == false` → Check F does not apply.  
   - `supplier_tier == "premium"` → Tentatively apply Check B.  
   - `data_access == "personal"` → Tentatively apply Check A.  

2. **Inspect applicable checks**:  
   - Call `inspect("P1", "D")` for Check D.  
   - Call `inspect("P1", "E")` for Check E.  
   - Call `inspect("P1", "A")` and `inspect("P1", "B")` for tentative checks.  

3. **Compile findings**:  
   - Use `evidence_id` from each inspection.  
   - If any finding is defective (e.g., Check E has "data_terms_missing"), set decision to `request_changes`.  

4. **Submit report**:  
   - Call `submit_report("P1", { "checks": [...], "decision": "approve" / "request_changes" })`.  

## Cautions  
- **Budget limits**: Ensure inspections and submission stay within 12 calls.  
- **Unresolved dependencies**: Check A/B may require additional data; proceed with caution.  
- **Defective material**: Inspecting defective material still earns reward 1 but must be reported.  
- **Duplicate entries**: Avoid duplicate checks in the report to prevent zero report credit.  

Current observations and environment feedback always override this skill.