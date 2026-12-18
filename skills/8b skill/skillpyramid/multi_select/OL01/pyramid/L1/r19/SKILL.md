---
name: multi-select-ol01-r19
description: |
  Determines required sections when relocation support is not requested
---

# Relocation Support Decision

## Purpose
Evaluates whether relocation support (e) is required based on employee attributes, while managing mandatory sections like appointments.

## When to Use
When assessing section requirements for employees who did not request relocation support (support_requested = false).

## Inputs / Expected Context
- cross_city_move: Boolean indicating city relocation
- support_requested: Boolean indicating relocation support request
- cohort_training: Boolean indicating training participation
- normally_remote: Boolean indicating remote work status

## Workflow
1. Check if support_requested is false [reuse skill: appointment-scheduling | when: appointment is needed | provides: scheduled appointment]
2. If support_requested is false, exclude relocation support (e) from required sections
3. Include appointment (a) due to cohort_training = true
4. Include training schedule (c) for cohort training
5. Include remote access (f) for normally_remote = true
6. Exclude referral award (x) and anniversary benefit (y) as unsupported

## Verification
Confirm that sections a, c, and f are included while e, x, and y are excluded.

## Constraints / Guardrails
- Must follow the explicit policy that excludes e when support_requested = false
- Appointments (a) are always required for onboarding
- Cannot include sections without direct policy support

## Output
Section selection list excluding relocation support (e) when support_requested = false
