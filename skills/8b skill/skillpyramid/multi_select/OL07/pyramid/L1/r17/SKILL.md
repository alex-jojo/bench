---
name: onboarding-section-selection-based-on-attributes
description: |
  Selects required onboarding sections using attribute-based rules while reusing the mandatory appointment skill
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections using attribute-based rules, including mandatory appointment via reuse.

## When to Use
When determining required sections for new employee onboarding workflows.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Onboarding request for new hire

## Workflow
[reuse skill: appointment-required | when: onboarding workflow | provides: mandatory appointment]
1. Always include section "b" (Onboarding contact)
2. Add section "c" (Training schedule) if cross_city_move = true
3. Add section "f" (Remote access) if normally_remote = false and company_equipment = true
4. Consider sections "x" (Referral award) and "y" (Anniversary benefit) based on untested conditions

## Verification
Check that section "a" is present via the reused skill and other sections align with attribute conditions.

## Constraints / Guardrails
- Must include section "a" via appointment-required
- Section "d" (Equipment handover) excluded when company_equipment = true
- Sections "x" and "y" may depend on untested conditions

## Output
Onboarding draft with required sections based on employee attributes
