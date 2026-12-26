---
name: multi-select-ol03-r02
description: |
  Section Inclusion Rules Based on Flags with Reuse of Position/Start Date and Contact Info
---

# Section Inclusion Rules Based on Flags

## Purpose
Determines which sections to include in onboarding letters based on employee attributes using foundational position/start date and contact info sections

## When to Use
When generating an onboarding letter that requires conditional section inclusion based on employee attributes

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, support_requested, normally_remote
- Reuse reference to position-start-date-contact-info for mandatory sections

## Workflow
[reuse skill: position-start-date-contact-info | when: onboarding letter generated | provides: position/start date and contact info]

1. If `cohort_training` is true, write Section "c" (Training Session & Date) with training details
2. If both `cross_city_move` and `support_requested` are true, write Section "e" (Relocation Contact & Deadline) with relocation details
3. If `normally_remote` is true, write Section "f" (Access Slot) with remote access information

## Verification
Confirm:
- Sections A and B from position-start-date-contact-info are present
- Conditional sections (C, E, F) appear only when their respective flags are true
- No duplicate sections exist
- All fields contain correct values for the employee's attributes

## Constraints / Guardrails
- Must include exactly one copy of sections A and B from position-start-date-contact-info
- Conditional sections (C, E, F) are only added when their flags are true
- No section may be added that isn't explicitly required by the flag conditions
- Reuse reference must be used for foundational sections
- No modifications to the position-start-date-contact-info skill are permitted

## Output
Onboarding letter containing mandatory position/start date and contact information sections, plus conditional sections based on employee attributes
