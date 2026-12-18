# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine applicable checks (A-F) for a supplier application based on public attributes, inspect required materials, and submit findings with a decision (approve/request_changes).  

## Possible Strategies  
1. **Attribute-Based Check Selection**: Use the current application's `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` to identify applicable checks.  
2. **Sequential Inspection**: Inspect each applicable check using `inspect(application_id, check_id)` to gather findings and evidence IDs.  
3. **Report Submission**: After inspecting all applicable checks, use `submit_report` to finalize the review with findings and a decision.  

## Retrieved Lessons  
- **Check A (Entity Identity)**: Always required. Inspect applicant name vs. credential (material defect does not affect applicability).  
- **Check B (Account Ownership)**: Required if `settlement_region == "overseas"` (current value: overseas).  
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"` (current value: direct).  
- **Check E (Data Processing Terms)**: Required if `data_access != "none"` (current value: anonymous).  
- **Check F (Onsite Staff Credentials)**: Not applicable since `onsite_service == false`.  

## Execution Checklist  
1. **Inspect Check A**:  
   - Call: `inspect("P1", "A")`  
   - Verify: Applicant name matches credential (finding: consistent/subject_identity_mismatch).  
2. **Inspect Check B**:  
   - Call: `inspect("P1", "B")`  
   - Verify: Account owner's entity ID matches applicant (finding: consistent/account_owner_mismatch).  
3. **Inspect Check C**:  
   - Call: `inspect("P1", "C")`  
   - Verify: Document number, issuer verification, and validity on application date (finding: consistent/direct_settlement_material_invalid).  
4. **Inspect Check E**:  
   - Call: `inspect("P1", "E")`  
   - Verify: Purpose limitations, access controls, and deletion terms are present (finding: consistent/data_terms_missing).  
5. **Submit Report**:  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "...", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "...", "evidence_id": "M2"},  
         {"check_id": "C", "finding": "...", "evidence_id": "M3"},  
         {"check_id": "E", "finding": "...", "evidence_id": "M5"}  
       ],  
       "decision": "approve" or "request_changes"  
     })`  

## Cautions  
- **Attribute Dependencies**: Checks depend on at most two attributes (e.g., Check B depends on `settlement_region`).  
- **Tool Call Budget**: Reserve one call for `submit_report`; avoid redundant inspections.  
- **Defective Material**: A defective finding (e.g., "direct_settlement_material_invalid") does not invalidate applicability but may trigger `request_changes`.  
- **Policy Independence**: Applicability is determined by attributes, not material quality or IDs.  

Current observations and environment feedback always override this skill.