---
name: onboarding-section-selection-policy
description: |
  Select onboarding sections based on employee attributes and fixed policy rules
---

# Onboarding Section Selection Policy

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## When to Use
When processing a new employee onboarding request with the following attributes:
- support_requested (bool)
- company_equipment (bool)
- normally_remote (bool)
- cross_city_move (bool)
- cohort_training (bool)

## Inputs / Expected Context
- Employee onboarding request with the five defined attributes
- Fixed policy rules for section inclusion/exclusion
- Catalog of available sections (a-f,x,y)

## Workflow
1. **Always include** section a (Appointment) for all new hires
2. **Include** section c (Training schedule) if cohort_training is true
3. **Include** section f (Remote access) if normally_remote is true
4. **Include** section d (Equipment handover) if company_equipment is true
5. **Include** section e (Relocation support) if both support_requested and cross_city_move are true
6. **Include** sections x (Referral award) and y (Anniversary benefit) based on company-wide policy (not directly tied to specific attributes)
7. **Exclude** sections not explicitly required by the above rules

## Verification
- Confirm that all required sections are included based on the factual attributes
- Ensure no unneeded sections are added
- Verify task success through system confirmation

## Constraints / Guardrails
- Do not assume section requirements based solely on section names
- Follow policy rules strictly even if they contradict intuitive expectations
- Treat x and y as policy-driven inclusions rather than attribute-dependent

## Output
A complete set of required section IDs (a-f,x,y) selected according to the policy rules and employee attributes, with each required ID added exactly once.
