---
name: multi-select-ol09-r20
description: |
  Skill for onboarding sections when support requested and equipment not provided
---

# Onboarding with Relocation Support

## Purpose
Includes required sections when relocation support is requested and company equipment is not issued.

## When to Use
When `support_requested` is true and `company_equipment` is false.

## Inputs / Expected Context
- `support_requested`: true
- `company_equipment`: false
- `cross_city_move`: false (implicitly)
- `normally_remote`: true (implicitly)
- `cohort_training`: false (implicitly)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the first required step.  
Add section "d" (Equipment handover) despite `company_equipment` being false.  
Add section "x" (Referral award) as part of relocation support package.

## Verification
Confirm sections "a", "d", and "x" are included in the draft.  
Verify "a" is added through the reuse reference.

## Constraints / Guardrails
- Must include "a" via reuse reference
- "d" included despite `company_equipment` being false
- "x" added as part of support package

## Output
Sections "a" (Appointment), "d" (Equipment handover), and "x" (Referral award) added to the work order.
