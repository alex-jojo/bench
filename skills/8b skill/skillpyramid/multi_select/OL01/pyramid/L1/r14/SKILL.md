---
name: multi-select-ol01-r14
description: |
  Onboarding sections for same-city employees with relocation support requests
---

# Onboarding Sections for Same-City Relocation Support

## Purpose
Determines required onboarding sections for employees staying in the same city who requested relocation support, with specific workflow dependencies.

## When to Use
When cross_city_move=false, support_requested=true, normally_remote=false, company_equipment=false, and cohort_training=true.

## Inputs / Expected Context
- cross_city_move: false
- support_requested: true
- normally_remote: false
- company_equipment: false
- cohort_training: true

## Workflow
1. [reuse skill: appointment-scheduling | when: cross_city_move=false and support_requested=true and normally_remote=false and company_equipment=false and cohort_training=true | provides: Appointment scheduling]
2. Add section b (Onboarding contact) for coordination
3. Add section d (Equipment handover) due to no company equipment
4. Add section f (Remote access) for on-site work
5. Add section x (Referral award) as standard benefit
6. Add section y (Anniversary benefit) for long-term retention

## Verification
Confirm all required sections (a, b, d, f, x, y) are added and confirmed successful.

## Constraints / Guardrails
- Must follow appointment scheduling before adding other sections
- Cannot omit sections a, b, d, f, x, y under these conditions
- Requires direct coordination with onboarding contact for section b

## Output
Complete onboarding section set including appointment, contact, equipment, remote access, and benefits
