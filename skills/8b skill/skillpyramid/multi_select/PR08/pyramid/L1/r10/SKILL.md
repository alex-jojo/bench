---
name: multi-select-pr08-r10
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks (A-F) are applicable based on application attributes and provides a structured review procedure.

## When to Use
- When evaluating check applicability for supplier applications
- When determining mandatory checks (A and B) and conditional checks (C-F)
- For applications with settlement_channel, data_access, onsite_service, and tier attributes

## Inputs / Expected Context
- Application ID
- Settlement_region (domestic/overseas)
- Settlement_channel (direct/platform)
- Data_access (none/anonymous/personal)
- Onsite_service (true/false)
- Supplier_tier (standard/premium)

## Workflow
[reuse skill: always-required-checks-a-b | when: entity identity or account ownership checks | provides: mandatory verification of A and B]

1. **Check A (Entity Identity)**  
   [reuse skill: always-required-checks-a-b | when: verifying applicant name matches credential]  
   - Record finding and evidence ID from successful inspection.  

2. **Check B (Account Ownership)**  
   [reuse skill: always-required-checks-a-b | when: verifying entity ID match]  
   - Record finding and evidence ID from successful inspection.  

3. **Check C (Direct settlement documents)**  
   - Required if `settlement_channel == "direct"`.  
   - Observation: Reward 0 (step 1) for `settlement_channel == "platform"`, confirming inapplicability.  

4. **Check D (Platform payment authorization)**  
   - Required if `settlement_channel == "platform"`.  
   - Observation: Reward 1 (step 6) for `settlement_channel == "platform"`.  

5. **Check E (Data processing terms)**  
   - Required if `data_access == "anonymous"`.  
   - Observation: Reward 1 (step 2) for `data_access == "anonymous"`.  

6. **Check F (Onsite staff credentials)**  
   - Required if `onsite_service == true`.  
   - Observation: Reward 1 (step 3) for `onsite_service == true`.  

7. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm all checks (A-F) are inspected with valid findings.  
- Ensure mandatory checks (A and B) are always included.  
- Validate conditional checks (C-F) match attribute conditions.  

## Constraints / Guardrails
- **Always Required**: Checks A and B are mandatory for all applications.  
- **Attribute Dependencies**: Checks C-F depend on settlement_channel, data_access, and onsite_service.  
- **Material Quality**: Defective findings require `request_changes` but do not invalidate check applicability.  

## Output
- Findings for all applicable checks (A-F) with evidence IDs.  
- Decision: `approve` or `request_changes` based on findings.
