# Supplier Application Review Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Systematically evaluate a supplier application by determining applicable checks (A-F) based on public attributes, inspecting materials, and submitting a report with approval or change requests.  

## Possible Strategies  
1. Use attribute rules to identify applicable checks:  
   - **Check A** (Entity Identity): Always required.  
   - **Check C** (Direct Settlement Documents): Required due to `settlement_channel == "direct"`.  
   - **Check E** (Data Processing Terms): Required due to `data_access == "personal"`.  
   - **Check F** (Onsite Staff Credentials): Required due to `onsite_service == true`.  
   - **Checks B and D**: Not required for this application.  

2. Inspect materials for each applicable check using the `inspect` tool.  
3. Compile findings and evidence IDs from inspections.  
4. Submit a report with `approve` or `request_changes` based on findings.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**:  
  - Check A is always required.  
  - Check C depends on `settlement_channel == "direct"`.  
  - Check E depends on `data_access == "personal"`.  
  - Check F depends on `onsite_service == true`.  

## Execution Checklist  
1. **Determine Applicable Checks**:  
   - Confirm `settlement_channel == "direct"` → Check C required.  
   - Confirm `data_access == "personal"` → Check E required.  
   - Confirm `onsite_service == true` → Check F required.  
   - Check A is always required.  

2. **Inspect Materials**:  
   - Call `inspect("P1", "A")` to verify entity identity.  
   - Call `inspect("P1", "C")` to validate direct settlement documents.  
   - Call `inspect("P1", "E")` to confirm data processing terms.  
   - Call `inspect("P1", "F")` to verify onsite staff credentials.  

3. **Compile Findings**:  
   - Collect `finding` and `evidence_id` from each successful `inspect` call.  

4. **Submit Report**:  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})` after inspecting all applicable checks.  

## Cautions  
- Attribute dependencies may vary between applications; revalidate rules for each case.  
- Material defects (e.g., invalid documents) require inspection but do not automatically invalidate checks.  
- Always use explicit policy rules for check applicability, not assumptions.  
- Reserve one call for submission; avoid exceeding the 12-call budget.  

Current observations and environment feedback always override this skill.