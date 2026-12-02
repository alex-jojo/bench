---
name: multi-select-ol03-r15
description: |
  Manages conditional onboarding letter sections based on employee attributes
---

# Onboarding Letter Conditional Sections

## Purpose
Handles conditional sections (Relocation Contact/Deadline, Access Slot) based on employee attributes while reusing foundational sections

## When to Use
When generating an onboarding letter for an employee with specific attributes that require conditional sections

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)
- Employee's position name
- Start date
- Contact name
- Email address

## Workflow
[reuse skill: position-start-date-contact-info | when: generating foundational sections | provides: position/start date and contact info]
1. Write Section E (Relocation Contact/Deadline) if `cross_city_move` or `support_requested` is true
2. Write Section F (Access Slot) if `normally_remote` is true

## Verification
Confirm conditional sections E and F are present with correct field values when their respective flags are true. Ensure foundational sections are handled via reuse.

## Constraints / Guardrails
- Must include exactly one copy of conditional sections when required
- Conditional sections are only included when their respective flags are true
- No duplicate sections allowed
- Reuse reference must be used for foundational sections
- No implementation for sections C/D (training/equipment) as they are excluded by false flags

## Output
Onboarding letter containing conditional sections E/F when applicable, with foundational sections handled via reuse
