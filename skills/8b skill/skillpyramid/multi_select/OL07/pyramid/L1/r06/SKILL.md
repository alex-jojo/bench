---
name: multi-select-ol07-r06
description: |
  Onboarding Section Selection for Remote Relocation Cases with Appointment Delegation
---

# Onboarding Section Selection for Remote Relocation Cases

## Purpose
Selects required onboarding sections for remote employees undergoing relocation with specific attributes while delegating appointment management to a specialized skill.

## When to Use
When handling remote relocations with these conditions:  
- cross_city_move = true  
- support_requested = true  
- normally_remote = true  
- cohort_training = false  
- company_equipment = false  

## Inputs / Expected Context
- Employee attributes: cohort_training, support_requested, cross_city_move, normally_remote, company_equipment

## Workflow
[reuse skill: appointment-required | when: remote relocation | provides: mandatory appointment]
1. Add section "c" (Training schedule) since cohort_training = false
2. Add section "d" (Equipment handover) due to relocation logistics
3. Add section "x" (Referral award) for cross_city_move and support_requested

## Verification
Confirm sections "a" (via appointment-required), "c", "d", and "x" are present in the draft.

## Constraints / Guardrails
- Must include "a" through reuse reference
- Other sections depend on specific attribute values
- Cannot assume "e" (Relocation support) or "f" (Remote access) without explicit policy

## Output
Onboarding draft with sections a (via reuse), c, d, and x for remote relocation cases
