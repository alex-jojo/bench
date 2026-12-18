---
name: multi-select-ol12-r09
description: |
  Ensures proper inclusion of required sections based on employee attributes with reuse of foundational components
---

# Section Selection with Reuse

## Purpose
Selects onboarding sections based on employee attributes while reusing foundational components to ensure consistency.

## When to Use
- When determining required sections for an onboarding workflow
- When verifying section inclusion against policy rules

## Inputs / Expected Context
- Employee attributes: `support_requested`, `company_equipment`, `normally_remote`, `cohort_training`
- Onboarding workflow context

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
1. Evaluate `support_requested` = true → include section e (Relocation support)
2. Check `company_equipment` = false → exclude section d (Equipment handover)
3. Verify `normally_remote` = true → assess need for section f (Remote access)
4. Confirm all decisions align with policy constraints

## Verification
- Confirm section a (Appointment) is present via reuse
- Validate inclusion/exclusion of other sections against attribute values
- Ensure no policy violations in section selection

## Constraints / Guardrails
- Cannot override inclusion of section a (Appointment)
- Must follow explicit rules for section e, d, and f
- Reuse of foundational components is mandatory for consistency

## Output
- Onboarding sections selected and validated according to policy rules
