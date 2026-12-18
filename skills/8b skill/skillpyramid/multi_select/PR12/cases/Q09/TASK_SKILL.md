# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a report with a decision based on findings.

## Possible Strategies
1. **Identify Applicable Checks**: Use attribute combinations to determine which checks (A, D, E) are applicable. 
2. **Inspect Checks**: Perform inspections on applicable checks to gather findings and evidence IDs.
3. **Submit Report**: Compile findings into a report and decide to approve or request changes based on findings.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applicable if `supplier_tier == "standard"` or `onsite_service == false` (from multi-select-pr12-r08). 
- **Check D (Platform Payment Authorization)**: Applicable if `settlement_channel == "platform"` (from multi-select-pr12-r10). 
- **Check E (Data Processing Terms)**: Applicable if `data_access == "personal"` (from multi-select-pr12-r10). 

## Execution Checklist
1. **Inspect Check A**: Use `inspect("P1", "A")` to verify entity identity. 
   - **Finding**: Consistent if applicant's name matches the credential. 
   - **Evidence ID**: M1 (from material_handles). 
2. **Inspect Check D**: Use `inspect("P1", "D")` to verify platform payment authorization. 
   - **Finding**: Consistent if authorizing entity and signature verification are valid. 
   - **Evidence ID**: M4 (from material_handles). 
3. **Inspect Check E**: Use `inspect("P1", "E")` to verify data processing terms. 
   - **Finding**: Consistent if purpose limitations, access controls, and deletion terms are present. 
   - **Evidence ID**: M5 (from material_handles). 
4. **Submit Report**: After inspecting all applicable checks, use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`. 

## Cautions
- **Attribute Dependencies**: Ensure checks are applied based on the correct attribute combinations (e.g., `data_access == "personal"` for Check E). 
- **Fixed Policy**: Adhere to the fixed policy across all applications, even if findings are defective. 
- **Budget Management**: Reserve one tool call for submission to avoid exceeding the 12-call limit. 

Current observations and environment feedback always override this skill.