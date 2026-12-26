---
name: multi-select-pr09-r08
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules

## Purpose
Apply applicability rules for supplier application checks using atomic operations for entity identity (Check A) and onsite staff credentials (Check F).

## When to Use
- When evaluating applicability of checks based on attribute values
- When needing to delegate specific checks to atomic skills

## Inputs / Expected Context
- Application ID
- `settlement_channel`, `supplier_tier`, `onsite_service`, `data_access` attributes
- Applicant name and credential information
- Staff member's employer and credential validity

## Workflow
1. **Check C (Direct settlement documents)**  
   - Inspect Check C if `settlement_channel` is direct

2. **Check D (Platform payment authorization)**  
   - Inspect Check D if `settlement_channel` is platform

3. **Check B (Account ownership)**  
   - Inspect Check B if `supplier_tier` is premium

4. **Check A (Entity identity)**  
   - [reuse skill: check-a-and-f-identity-and-credentials | when: always required | provides: check_a_applicability]  
   - Inspect Check A unconditionally

5. **Check F (Onsite staff credentials)**  
   - [reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: check_f_applicability]  
   - Inspect Check F if `onsite_service` is true

6. **Check E (Data processing terms)**  
   - Inspect based on unobserved attributes (e.g., `data_access` or `supplier_tier`)

## Verification
- Confirm attribute-based applicability for delegated checks
- Validate inspection evidence for all applicable checks
- Ensure unresolved cases are properly noted

## Constraints / Guardrails
- Must inspect all applicable checks even if one fails
- Delegates Check A and F to atomic skill for reuse
- Maintains distinct workflows for non-shared checks

## Output
- Findings for all applicable checks
- Evidence IDs from inspections
- Final decision (approve/request_changes)
