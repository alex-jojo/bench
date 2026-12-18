# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review the supplier application by determining applicable checks (A-F) based on public attributes, inspecting required validations, and submitting findings with evidence IDs.  

## Possible Strategies  
1. **Determine applicable checks** using attribute interactions:  
   - Always inspect **Check A (Entity Identity)**.  
   - Inspect **Check B (Account Ownership)** if `supplier_tier == "standard"` or `data_access == "anonymous"`.  
   - Inspect **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`.  
   - Inspect **Check E (Data Processing Terms)** if `data_access == "personal"`.  
   - Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.  
2. **Inspect each applicable check** to validate material consistency.  
3. **Aggregate findings** and submit a report with decision (`approve` or `request_changes`).  

## Retrieved Lessons  
- **Check A**: Always required (no attribute dependency).  
- **Check B**: Required if `supplier_tier == "standard"` (current value) or `data_access == "anonymous"` (not applicable here).  
- **Check D**: Required if `settlement_channel == "platform"` (current value).  
- **Check E**: Required if `data_access == "personal"` (current value).  
- **Check F**: Excluded since `onsite_service == false`.  
- **Check C**: Excluded since `settlement_channel == "platform"` (not direct).  

## Execution Checklist  
1. **Inspect Check A** (`application_id: "P1"`, `check_id: "A"`) to verify entity identity consistency.  
2. **Inspect Check B** (`application_id: "P1"`, `check_id: "B"`) to compare account ownership.  
3. **Inspect Check D** (`application_id: "P1"`, `check_id: "D"`) for platform payment authorization.  
4. **Inspect Check E** (`application_id: "P1"`, `check_id: "E"`) to validate data processing terms.  
5. **Collect findings** (e.g., `finding: "consistent"`, `evidence_id: "M1"`).  
6. **Submit report** with all applicable checks, findings, and decision.  

## Cautions  
- **Check B** may depend on untested attributes (e.g., `data_access`).  
- Ensure findings match inspection results (e.g., `subject_identity_mismatch` requires `request_changes`).  
- Use `submit_report` only after inspecting all applicable checks.  
- Do not inspect non-applicable checks (e.g., Check C for `platform` channel).  

Current observations and environment feedback always override this skill.