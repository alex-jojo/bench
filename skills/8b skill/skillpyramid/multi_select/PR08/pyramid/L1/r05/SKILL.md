---
name: multi-select-pr08-r05
description: |
  Supplier Application Review Rules with Always Required Checks
---

# Supplier Application Review Rules

## Purpose
Provides a reusable capability to review supplier applications by delegating mandatory checks (A and B) to a lower-level skill and retaining specific rules for other checks (C-F).

## When to Use
- When reviewing supplier applications with attributes that determine check applicability
- Always requires checks A and B regardless of other attributes
- Applies to applications with settlement_channel, data_access, onsite_service, and supplier_tier attributes

## Inputs / Expected Context
- Application ID
- Supplier attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Applicant's name, credential, entity ID, and account owner's entity ID

## Workflow
[reuse skill: always-required-checks-a-b | when: always required | provides: entity identity and account ownership verification]

1. **Inspect Mandatory Checks**  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")` to verify entity identity and account ownership  
   - Record findings and evidence IDs from successful inspections  

2. **Evaluate Conditional Checks**  
   - **Check C (Direct Settlement Documents)**: Inspect if `settlement_channel == "direct"`  
   - **Check D (Platform Payment Authorization)**: Inspect if `settlement_channel == "platform"`  
   - **Check E (Data Processing Terms)**: Inspect if `data_access == "personal"`  
   - **Check F (Onsite Staff Credentials)**: Inspect if `onsite_service == true`  

3. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs  
   - Use `request_changes` if any findings are defective (e.g., mismatches)  
   - Approve if all checks pass without defects  

## Verification
- Confirm mandatory checks (A and B) are always inspected and have valid findings  
- Ensure conditional checks (C-F) are evaluated based on their respective attributes  
- Validate report includes all applicable checks and correct decision  

## Constraints / Guardrails
- **Always Required**: Checks A and B must be inspected regardless of other attributes  
- **Conditional Checks**: C-F depend on specific attributes (settlement_channel, data_access, onsite_service)  
- **Defective Material**: Defective findings require `request_changes` but do not invalidate check requirements  

## Output
- Findings for all applicable checks with evidence IDs  
- Decision: `approve` or `request_changes` based on findings
