---
name: multi-select-ol09-r08
description: |
  Skill for onboarding workflow with relocation support and cohort training requirements
---

# Onboarding with Relocation Support and Training

## Purpose
Handles onboarding workflows where employees request relocation support and require cohort training, while ensuring mandatory appointment inclusion.

## When to Use
When cross_city_move = false, support_requested = true, and cohort_training = true.

## Inputs / Expected Context
- cross_city_move: false
- support_requested: true
- cohort_training: true
- normally_remote: false (on-site work)
- company_equipment: false (equipment not issued)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the first required step.  
Add section "b" (Onboarding contact) for all onboarding processes.  
Add section "c" (Training schedule) due to cohort_training = true.  
Add section "e" (Relocation support) because support_requested = true.  

## Verification
Confirm sections "a", "b", "c", and "e" are included in the draft.  
Verify sections "d", "f", and "x" are excluded as they are not required under these conditions.

## Constraints / Guardrails
- Must include "a" (Appointment) via reuse reference.  
- Excludes "d" (Equipment handover) as company_equipment = false.  
- Excludes "f" (Remote access) as normally_remote = false.  
- Excludes "x" (Referral award) as unrelated to the scenario.

## Output
Sections "a" (Appointment), "b" (Onboarding contact), "c" (Training schedule), and "e" (Relocation support) added to the onboarding work order.
