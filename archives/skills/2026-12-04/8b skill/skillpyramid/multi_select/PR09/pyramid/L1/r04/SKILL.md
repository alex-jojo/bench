---
name: multi-select-pr09-r04
description: |
  Supplier Application Review Rules with Reused Atomic Checks
---

# Supplier Application Review Rules

## Purpose
Evaluate supplier applications by applying conditional checks based on application attributes, reusing atomic validation for entity identity and onsite staff credentials.

## When to Use
- When reviewing supplier applications with attributes like `settlement_region`, `onsite_service`, and `supplier_tier`

## Inputs / Expected Context
- Application ID
- `settlement_region` (domestic/overseas)
- `settlement_channel` (direct/platform)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. **Check C (Direct settlement documents)**  
   - Inspect only if `settlement_region == "domestic"` and `settlement_channel == "direct"`.

2. **Check F (Onsite staff credentials)**  
   - [reuse skill: check-a-and-f-identity-and-credentials | when: `onsite_service == true` | provides: onsite staff credential validation]  
   - If `onsite_service == true`, validate staff credentials through the shared atomic skill.

3. **Check A (Entity identity)**  
   - [reuse skill: check-a-and-f-identity-and-credentials | when: always required | provides: entity identity verification]  
   - Always verify applicant name matches credential using the shared atomic skill.

4. **Check B (Account ownership)**  
   - Verify account owner's entity ID matches applicant's entity ID directly, as no shared atomic skill exists for this check.

5. **Check D/E (Platform payment authorization/data processing terms)**  
   - Inspect based on additional attributes or context not covered by shared atomic checks.

## Verification
- Check C: Confirm document number, issuer verification, and validity on application date.
- Check F: Confirm credential validity when `onsite_service == true`.
- Check A: Confirm name match in inspection evidence.
- Check B: Confirm entity ID match between applicant and account owner.

## Constraints / Guardrails
- Check C is skipped for overseas settlements.
- Check F and A must always be inspected, even if other checks fail.
- Check B requires direct verification without reuse.

## Output
- Findings for all applicable checks
- Evidence IDs from inspections
- Decision: approve if all applicable checks pass, request changes if any defective findings
