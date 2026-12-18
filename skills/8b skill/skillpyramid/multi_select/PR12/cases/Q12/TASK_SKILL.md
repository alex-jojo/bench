# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by inspecting required checks based on attribute combinations and submitting compliant reports. The skill ensures all applicable checks are completed before making a decision.

## Possible Strategies
1. **Attribute-Based Inspection**: Use the five public attributes to determine applicable checks.
2. **Sequential Execution**: Inspect checks in any order, prioritizing those with clear applicability rules.
3. **Defect Handling**: Complete all applicable checks even if defects are found, then decide to approve or request changes.

## Retrieved Lessons
- **Check Applicability**: Use attribute combinations (e.g., `settlement_channel`, `onsite_service`, `data_access`, `supplier_tier`) to determine which checks are required.
- **Policy Compliance**: Follow the fixed review policy where each check depends on at most two attributes.
- **Defect Tolerance**: Continue inspecting all applicable checks even if defects are found in some.

## Execution Checklist
1. **Inspect Check D (Platform payment authorization)**:  
   - **Applicable when**: `settlement_channel == "platform"` (current value: platform).  
   - Use `inspect("P1", "D")` to verify authorizing entity and signature verification.

2. **Inspect Check F (Onsite staff credentials)**:  
   - **Applicable when**: `onsite_service == true` (current value: true).  
   - Use `inspect("P1", "F")` to verify staff credentials and employer.

3. **Inspect Check B (Account ownership)**:  
   - **Applicable when**: `data_access == "none"` (current value: none) or `settlement_region == "domestic"` (current value: domestic).  
   - Use `inspect("P1", "B")` to compare entity IDs.

4. **Inspect Check A (Entity identity)**:  
   - **Applicable when**: `supplier_tier == "standard"` (current value: standard) or `onsite_service == false` (current value: true).  
   - Use `inspect("P1", "A")` to compare applicant's name with credential.

5. **Submit Report**:  
   - After inspecting all applicable checks, compile findings and evidence IDs.  
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})` based on findings.

## Cautions
- **Attribute Dependencies**: Ensure checks are inspected based on attribute combinations, not check names.  
- **Defect Handling**: Continue inspecting all checks even if defects are found in some.  
- **Budget Management**: Reserve one tool call for submission; ensure 12 calls are used efficiently.  
- **Policy Adherence**: Follow the fixed review policy strictly, using only the five public attributes to determine applicability.

Current observations and environment feedback always override this skill.