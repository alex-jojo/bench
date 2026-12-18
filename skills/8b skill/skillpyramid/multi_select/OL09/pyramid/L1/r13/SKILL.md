---
name: multi-select-ol09-r13
description: |
  Skill for handling onboarding sections when cross-city move and relocation support are requested
---

# Onboarding with Relocation Support

## Purpose
Adds required sections for employees moving across cities and requesting relocation support.

## When to Use
When `cross_city_move = true` and `support_requested = true`.

## Inputs / Expected Context
- `cross_city_move = true`
- `support_requested = true`

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "x" (Referral award) and "y" (Anniversary benefit) as required steps when relocation support is requested.  
Add section "a" (Appointment) as the foundational step through the reused skill.

## Verification
Confirm sections "a", "x", and "y" are included in the draft before proceeding.

## Constraints / Guardrails
- Must include "a" through reuse; no exceptions.
- "x" and "y" are conditionally required based on relocation support.

## Output
Sections "a" (Appointment), "x" (Referral award), and "y" (Anniversary benefit) added to the work order.
