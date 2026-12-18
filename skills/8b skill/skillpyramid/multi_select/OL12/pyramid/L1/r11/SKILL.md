---
name: multi-select-ol12-r11
description: |
  Ensures core onboarding sections are included while addressing conditional requirements
---

# Onboarding Section Selection with Appointment Guarantee

## Purpose
Selects required onboarding sections while ensuring the foundational Appointment (a) section is always included through a reusable component.

## When to Use
- When determining required onboarding sections for new employees
- When resolving dependencies between section requirements

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `support_requested`, `normally_remote`, `cross_city_move`
- Onboarding workflow context

## Workflow
1. [reuse skill: always-appointment | when: onboarding workflow starts | provides: ensures section a is added]
2. Evaluate `support_requested = true` → include "e" (Relocation support)
3. Evaluate `cohort_training = true` → include "c" (Training schedule)
4. Evaluate `company_equipment = true` → include "d" (Equipment handover)
5. Evaluate `normally_remote = true` → consider "f" (Remote access) based on policy
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) as untested policies

## Verification
- Confirm section 'a' is present in the draft
- Validate conditional sections against fact values
- Ensure no untested sections are included

## Constraints / Guardrails
- Cannot override the mandatory inclusion of section 'a'
- Conditional sections must be evaluated against explicit policy rules
- Unresolved dependencies must be explicitly noted

## Output
- Complete onboarding section selection with guaranteed Appointment (a)
- Conditional sections based on verified employee attributes
