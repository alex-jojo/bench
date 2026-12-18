---
name: multi-select-ol12-r08
description: |
  Onboarding Sections for Remote Employees Without Equipment
---

# Onboarding Sections for Remote Employees Without Equipment

## Purpose
Determines required onboarding sections for remote employees without company equipment, including conditional sections like referral awards and anniversary benefits.

## When to Use
- When onboarding a remote employee without company-issued equipment
- When evaluating sections beyond the foundational Appointment (a)

## Inputs / Expected Context
- `normally_remote = true`
- `company_equipment = false`
- `cross_city_move = false`
- `support_requested = true` (but not tied to relocation)
- No explicit referral or anniversary context

## Workflow
1. [reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
2. Validate inclusion through system checks
3. Proceed to evaluate other conditionally required sections

## Verification
- Confirm section 'a' (Appointment) is added via reuse
- Ensure no policy exceptions override its inclusion
- Validate conditional sections (x, y) based on untested policies

## Constraints / Guardrails
- Cannot exclude section 'a' due to policy
- Conditional sections (x, y) depend on untested policies
- Must follow workflow order for dependency validation

## Output
- Appointment (a) added via reuse
- Conditional sections (x, y) evaluated based on untested policies
