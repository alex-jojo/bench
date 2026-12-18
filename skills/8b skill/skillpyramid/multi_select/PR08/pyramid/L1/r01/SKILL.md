---
name: supplier-checks-applicability
description: |
  Determines applicable checks for supplier applications by reusing mandatory checks A and B
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluates which checks (A-F) apply to a supplier application based on attribute combinations, reusing mandatory checks A and B from a shared skill.

## When to Use
- When determining check applicability for supplier applications
- When evaluating which checks to inspect based on attributes
- After verifying mandatory checks A and B through the shared skill

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID
- Settlement region, channel, data access, and onsite service attributes

## Workflow
1. **Verify Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity and account ownership | provides: mandatory checks A and B]  
   - Inspect Check A (Entity Identity) and Check B (Account Ownership) using the shared skill

2. **Determine Applicability for Other Checks**  
   - Check C: If `settlement_channel` is "direct"  
   - Check D: If `settlement_channel` is "platform"  
   - Check E: If `data_access` is "personal" and terms are present  
   - Check F: If `onsite_service` is `true`  

3. **Inspect Applicable Checks**  
   - Use `inspect(application_id, check_id)` for each applicable check  
   - Record findings and evidence IDs from successful inspections  

4. **Submit Report**  
   - Include findings for all applicable checks (A-F) with evidence IDs  
   - Use `approve` if all findings are valid; otherwise, use `request_changes`

## Verification
- Confirm mandatory checks A and B are inspected via the shared skill  
- Ensure other checks are evaluated based on their attribute dependencies  
- Validate that all applicable checks are included in the report  

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required (no attribute dependencies)  
- **Attribute Dependencies**:  
  - Check C: `settlement_channel` = "direct"  
  - Check D: `settlement_channel` = "platform"  
  - Check E: `data_access` = "personal" + terms present  
  - Check F: `onsite_service` = `true`  
- **Material Quality**: Defective findings require `request_changes` but do not invalidate check requirements  

## Output
- Findings for all applicable checks (A-F) with evidence IDs  
- Decision: `approve` or `request_changes` based on findings
