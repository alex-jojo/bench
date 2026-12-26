# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes.  

## Possible Strategies  
1. Map each check (A-F) to its attribute conditions.  
2. Use the current application profile to determine applicable checks.  
3. Inspect all applicable checks sequentially.  
4. Submit findings and make a final decision.  

## Retrieved Lessons  
- **supplier-review-policy-framework**: Uses attribute-driven conditional checks for supplier reviews.  
- **multi-select-pr03-r13**: Handles premium tiers and overseas settlements in review workflows.  

## Execution Checklist  
1. Use the current application_id from the environment (`P1`).  
2. Identify applicable checks based on the profile:  
   - **Check A (Entity Identity)**: Applicable if `supplier_tier` is **premium** (current value: premium).  
   - **Check C (Direct Settlement Documents)**: Applicable if `settlement_channel` is **direct** (current value: direct).  
   - **Check F (Onsite Staff Credentials)**: Applicable if `onsite_service` is **true** (current value: true).  
   - **Check B, D, E**: Inapplicable due to profile values (`settlement_channel: direct`, `data_access: none`).  
3. For each applicable check:  
   - Call `inspect("P1", "A")`, `inspect("P1", "C")`, `inspect("P1", "F")`.  
   - Record the `finding` and `evidence_id` from each result.  
4. After inspecting all applicable checks:  
   - If any finding is defective (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`, `onsite_qualification_invalid`), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  
5. Call `submit_report("P1", { "checks": [...], "decision": ... })` with the compiled findings.  

## Cautions  
- Always complete all applicable checks even if a defect is found.  
- Ensure the application_id matches the current episode (`P1`).  
- Do not assume material consistency without inspection.  
- Respect the 12-call budget limit, reserving one call for submission.  

Current observations and environment feedback always override this skill.