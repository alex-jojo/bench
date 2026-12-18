---
name: multi-select-pr08-r19
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks apply to a supplier application based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes, reusing mandatory checks for entity identity (A) and account ownership (B).

## When to Use
- When evaluating check applicability for supplier applications
- When settlement_channel is "direct" (Check C)
- When onsite_service is true (Check F)
- When data_access is "anonymous" (Check E)
- Always requires checks A and B for entity verification and account ownership

## Inputs / Expected Context
- Application ID
- Settlement_region (domestic/overseas)
- Settlement_channel (direct/platform)
- Data_access (none/anonymous/personal)
- Onsite_service (true/false)
- Supplier_tier (standard/premium)
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID

## Workflow
1. [reuse skill: always-required-checks-a-b | when: always required | provides: entity identity and account ownership verification]
2. **Check C (Direct settlement documents)**  
   - Apply if `settlement_channel == "direct"`  
   - Use `inspect(application_id, "C")` to verify document number, issuer verification, and validity
3. **Check F (Onsite staff credentials)**  
   - Apply if `onsite_service == true`  
   - Use `inspect(application_id, "F")` to verify staff credentials
4. **Check E (Data processing terms)**  
   - Apply if `data_access == "anonymous"`  
   - Use `inspect(application_id, "E")` to verify purpose limitations, access controls, and deletion terms
5. **Check D (Platform payment authorization)**  
   - Apply if `settlement_channel == "platform"`  
   - Use `inspect(application_id, "D")` to verify authorizing entity and signature

## Verification
- Confirm mandatory checks A and B are always executed
- Validate conditional checks (C, E, F, D) based on attribute values
- Ensure all findings are properly documented with evidence IDs

## Constraints / Guardrails
- **Mandatory Checks**: A and B must always be executed regardless of other attributes
- **Conditional Checks**: C, E, F, D apply based on specific attribute values
- **No Attribute Dependencies**: A and B are not conditionally tied to settlement_region, settlement_channel, etc.
- **Defective Material**: Invalid findings in conditional checks require `request_changes` but do not affect mandatory checks

## Output
- Findings for all applicable checks (A, B, C, D, E, F) with evidence IDs
- Decision: `approve` if all mandatory checks pass and conditional checks are valid; `request_changes` if any defective findings exist
