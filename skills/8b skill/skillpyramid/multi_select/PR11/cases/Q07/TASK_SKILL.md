# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review the supplier application by determining applicable checks based on public attributes, inspecting relevant materials, and submitting a report with findings and decision.  

## Possible Strategies  
1. **Determine Applicable Checks**: Use attribute combinations to identify which checks (A-F) apply based on the policy rules.  
2. **Inspect Materials**: For each applicable check, call `inspect(application_id, check_id)` to retrieve findings and evidence IDs.  
3. **Compile Report**: Submit findings and evidence IDs using `submit_report(application_id, report)` with a decision of `approve` or `request_changes`.  

## Retrieved Lessons  
- **Check A (Entity Identity)**: Always required. Inspect applicant name against credential.  
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.  
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.  
- **Check B (Account Ownership)**: Required if `supplier_tier == "premium"` or `settlement_region == "overseas"`.  
- **Check E (Data Processing Terms)**: Required if `data_access != "none"`.  
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.  

## Execution Checklist  
1. **Determine Applicable Checks**:  
   - Current attributes: `settlement_region="domestic"`, `settlement_channel="direct"`, `data_access="none"`, `onsite_service=true`, `supplier_tier="standard"`.  
   - Applicable checks: **A**, **C**, **F** (B, D, E do not apply based on attribute values).  

2. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "A")` to verify entity identity.  
   - Call `inspect("P1", "C")` to validate direct settlement documents.  
   - Call `inspect("P1", "F")` to confirm onsite staff credentials.  

3. **Compile Findings**:  
   - Collect `finding` and `evidence_id` from each successful `inspect` call.  

4. **Submit Report**:  
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})` after inspecting all applicable checks.  
   - If any finding is defective (e.g., "subject_identity_mismatch"), use `request_changes`.  

## Cautions  
- **Attribute Dependencies**: Checks depend on at most two attributes; ensure correct applicability.  
- **Material Defects**: Defective material does not affect check applicability but may trigger `request_changes`.  
- **Policy Independence**: Checks are not tied to material quality or IDs.  
- **Tool Budget**: Reserve one call for submission; avoid exceeding 12 tool calls.  

Current observations and environment feedback always override this skill.