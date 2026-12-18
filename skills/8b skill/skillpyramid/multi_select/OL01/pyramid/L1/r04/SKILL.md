---
name: multi-select-ol01-r04
description: |
  Onboarding workflow delegating appointment scheduling to a reusable skill
---

# Multi-Select Onboarding Workflow (R04)

## Purpose
Handles onboarding for employees staying in the same city with relocation support requests and remote work requirements by reusing appointment scheduling functionality.

## When to Use
When cross_city_move = false, support_requested = true, normally_remote = true, and cohort_training = true.

## Inputs / Expected Context
- cross_city_move: false
- support_requested: true
- normally_remote: true
- cohort_training: true
- Employee start date
- Onboarding coordinator contact information
- Available time slots

## Workflow
[reuse skill: appointment-scheduling | when: cross_city_move = false and support_requested = true and normally_remote = true and cohort_training = true | provides: Confirmed appointment details]

1. Add section b (Onboarding contact)
2. Add section c (Training schedule)
3. Add section d (Equipment handover)
4. Add section x (Referral award)
5. Add section y (Anniversary benefit)
6. Verify all sections are confirmed in the HR system

## Verification
Check that:
- Appointment record exists in HR system (via reused skill)
- Sections b, c, d, x, y are confirmed
- All required sections match the policy conditions

## Constraints / Guardrails
- Must include appointment scheduling through reuse reference before other sections
- Cannot skip core sections (b, c, d, x, y) under any policy conditions
- Requires direct coordination with onboarding contact

## Output
Complete onboarding package with scheduled appointment and core sections confirmed
