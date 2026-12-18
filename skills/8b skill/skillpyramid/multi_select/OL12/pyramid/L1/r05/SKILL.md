---
name: multi-select-ol12-r05
description: |
  Provisional Skill: Relocation Support (Section e) and Remote Access (Section f) Applicability
---

# Provisional Skill: Relocation Support (Section e) and Remote Access (Section f) Applicability

## Purpose
Determines applicability of relocation support (e) and remote access (f) based on employee attributes, while reusing the always-appointment skill for mandatory appointments.

## When to Use
- When evaluating section requirements for employees with relocation requests or remote work attributes
- As part of onboarding workflows requiring conditional section inclusion

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)
- `cohort_training` (boolean)
- `company_equipment` (boolean)

## Workflow
[reuse skill: always-appointment | when: onboarding | provides: appointment]
1. If `cross_city_move` is true, add section e ("Relocation support") regardless of `support_requested` status
2. If `normally_remote` is true, consider adding section f ("Remote access") based on policy implications
3. Evaluate other sections (b, c, d) through separate policy checks

## Verification
- Confirm section a is delegated via reuse
- Validate conditional additions of e and f against policy rules
- Ensure no direct section a inclusion remains

## Constraints / Guardrails
- Cannot override the always-appointment skill's mandatory inclusion
- Relocation support (e) depends on cross-city move policy, not just requests
- Remote access (f) requires explicit policy linkage to `normally_remote`

## Output
- Delegated appointment section (a)
- Conditional additions of e and f based on employee attributes
