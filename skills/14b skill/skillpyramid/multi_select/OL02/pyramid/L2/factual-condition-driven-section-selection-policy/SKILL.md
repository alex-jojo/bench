---
name: factual-condition-driven-section-selection-policy
description: |
  High-level onboarding section selection based on explicit factual conditions
---

# Factual Condition-Driven Section Selection Policy

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions rather than section names

## When to Use
When processing new employee onboarding work orders with defined factual attributes (normally_remote, support_requested, etc.)

## Inputs / Expected Context
Five factual attributes:
- normally_remote (boolean)
- support_requested (boolean)
- cross_city_move (boolean)
- company_equipment (boolean)
- cohort_training (boolean)

## Workflow
1. Always include "a" (Appointment) for all onboarding
2. Include "f" (Remote access) if normally_remote = true
3. Include "e" (Relocation support) if support_requested = true AND cross_city_move = true
4. Include "d" (Equipment handover) if company_equipment = true
5. Include "c" (Training schedule) if cohort_training = true
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy
7. Verify against policy to avoid assumptions based on section names

## Verification
- All required sections are included based on factual conditions
- No irrelevant sections are added
- Task submission contains exactly the required IDs

## Constraints / Guardrails
- Section names do not guarantee inclusion
- Policy rules must be explicitly verified
- Avoid adding sections based on assumptions about their names

## Output
Exact set of required section IDs based on factual conditions and policy rules
