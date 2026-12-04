# Supplier Application Check Applicability Rules  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) apply to the current application based on public attributes and conditional rules, then submit a report with findings and a decision.  

## Possible Strategies  
1. **Attribute Evaluation**: Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine applicable checks.  
2. **Rule Mapping**: Apply provisional rules from historical data (e.g., Check C applies when `settlement_channel == "direct"`).  
3. **Inspection Execution**: Use `inspect(application_id, check_id)` for each applicable check.  
4. **Report Compilation**: Submit findings and a decision (`approve` or `request_changes`) based on inspection results.  

## Retrieved Lessons  
- **supplier-application-check-applicability-rules**: High-level framework for determining check applicability using public attributes.  
- **multi-select-pr12-r01**: Check C applies when `settlement_channel == "direct"`; Check E applies when `data_access` is `anonymous` or `personal`.  
- **multi-select-pr12-r14**: Check A and B may apply when `data_access == "personal"`; Check F applies when `onsite_service == true`.  
- **multi-select-pr12-r06**: Check A and B are always required, but this conflicts with other rules.  

## Execution Checklist  
1. **Identify Attributes**:  
   - Current application: `settlement_channel == "direct"`, `data_access == "anonymous"`, `onsite_service == false`.  

2. **Determine Applicable Checks**:  
   - **Check C**: `settlement_channel == "direct"` → Apply.  
   - **Check E**: `data_access == "anonymous"` → Apply.  
   - **Check A/B**: No clear rule for `data_access == "anonymous"`; skip unless forced by policy.  
   - **Check D/F**: `settlement_channel != "platform"` and `onsite_service == false` → Skip.  

3. **Inspect Applicable Checks**:  
   - Call `inspect("P1", "C")` and `inspect("P1", "E")`.  

4. **Compile Report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" })` if all findings are consistent; otherwise, `request_changes`.  

## Cautions  
- **Conflicting Rules**: Check A/B may be always required (per R06) but lack clear attribute dependencies. Prioritize checks with confirmed rules (C, E).  
- **Budget Constraints**: Limit inspections to 12 calls; skip unconfirmed checks (A/B/D/F) to avoid exhaustion.  
- **Material Defects**: A defective finding (e.g., `subject_identity_mismatch`) does not negate applicability but triggers `request_changes`.  

Current observations and environment feedback always override this skill.