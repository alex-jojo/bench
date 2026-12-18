---
name: multi-select-pr08-r09
description: |
  Supplier Application Review Rules with Reuse of Mandatory Checks
---

# Supplier Application Review Rules

## Purpose
Provides a structured approach to review supplier applications by inspecting required checks based on application attributes, with reuse of mandatory checks for entity identity and account ownership.

## When to Use
- When reviewing supplier applications with attributes that determine check applicability
- When verifying entity identity (Check A) and account ownership (Check B) as always required checks
- For conditional checks based on settlement_channel, onsite_service, and other attributes

## Inputs / Expected Context
- Application ID
- Applicant's name, credential name, entity ID, and account owner's entity ID
- Settlement_channel, settlement_region, onsite_service, data_access, and supplier_tier attributes

## Workflow
1. [reuse skill: always-required-checks-a-b | when: always required | provides: mandatory entity identity and account ownership checks]
2. **Check D (Platform Payment Authorization)**  
   - Use `inspect(application_id, "D")` if `settlement_channel == "platform"`.  
   - Record finding and evidence ID from successful inspection.  
3. **Check F (Onsite Staff Credentials)**  
   - Use `inspect(application_id, "F")` if `onsite_service == true`.  
   - Record finding and evidence ID from successful inspection.  
4. **Submit Report**  
   - Include findings for all applicable checks with their evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm mandatory checks (A and B) are inspected and have valid findings.  
- Ensure conditional checks (D, F) are applied based on their respective attributes.  
- Validate that no attribute dependencies override the always-required nature of A and B.  

## Constraints / Guardrails
- **Always Required**: Checks A and B must be inspected regardless of other attributes.  
- **Conditional Checks**: Checks D and F apply only when their conditions are met.  
- **Material Quality**: Defective findings in conditional checks require `request_changes` but do not invalidate the mandatory checks.  

## Output
- Findings for all applicable checks (A, B, D, F) with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
