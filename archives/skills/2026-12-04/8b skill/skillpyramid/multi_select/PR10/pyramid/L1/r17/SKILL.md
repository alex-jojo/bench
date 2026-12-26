---
name: multi-select-pr10-r17
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules for supplier applications, delegating direct settlement verification to a shared atomic skill.

## When to Use
- When evaluating supplier applications with attributes affecting check applicability
- Specifically when `settlement_channel == "direct"`

## Inputs / Expected Context
- `settlement_channel` attribute value
- `data_access` attribute value
- `supplier_tier` attribute value
- `onsite_service` attribute value
- Application ID for inspections

## Workflow
1. **Check A (Entity identity)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]  
   - Inspect entity identity when `data_access` is `none`  
   - Validate credential matches applicant name  

2. **Check B (Account ownership)**  
   - Inspect account ownership when `supplier_tier` is `premium`  
   - Verify entity ID matches applicant ID  

3. **Check D (Platform payment authorization)**  
   - Inspect platform authorization when `settlement_channel` is `platform`  
   - Validate authorizing entity and signature  

4. **Check C (Direct settlement documents)**  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]  
   - Validate document number, issuer verification, and validity  
   - Requires `settlement_channel == "direct"`  

5. **Check F (Onsite staff credentials)**  
   - Inspect credentials when `onsite_service` is `true`  
   - Verify employer and credential validity  

## Verification
- Confirm all applicable checks return consistent findings  
- Validate reuse references trigger correctly based on attribute values  
- Ensure no duplicate inspections or missing checks  

## Constraints / Guardrails
- Only apply Check C when `settlement_channel == "direct"`  
- Maintain separate rules for `data_access`, `supplier_tier`, and `onsite_service`  
- Cannot be used for platform settlements or non-direct channels  

## Output
- Findings from all inspected checks  
- Evidence IDs from successful inspections  
- Final decision: `approve` or `request_changes` based on consistency
