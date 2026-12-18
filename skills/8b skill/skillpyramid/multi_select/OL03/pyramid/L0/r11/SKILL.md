---
name: multi-select-ol03-r11
description: |
  Provisional Skill: Relocation Support (Section e) Applicability with Appointment Requirement
---

# Provisional Skill: Relocation Support (Section e) Applicability

## Purpose
Determines when section e ("Relocation support") is required based on cross-city move status, while ensuring mandatory appointment section (a) is always included.

## When to Use
For employees undergoing onboarding with relocation considerations

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `normally_remote` (boolean)

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
[reuse skill: multi-select-ol03-r01 | when: cross_city_move is true | provides: relocation support section e]

## Verification
Confirm presence of section 'a' (appointment) and section 'e' (relocation support) when cross_city_move is true

## Constraints / Guardrails
- Section 'a' must always be included
- Section 'e' only required when cross_city_move is true
- Cannot override mandatory appointment requirement

## Output
Sections 'a' (appointment) and 'e' (relocation support) added to onboarding draft when applicable
