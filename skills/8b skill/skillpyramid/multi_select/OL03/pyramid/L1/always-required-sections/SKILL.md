---
name: always-required-sections
description: |
  Provides mandatory sections for onboarding letters by reusing position/start date and contact info functionality
---

# Always Required Sections

## Purpose
Delivers foundational sections (Position & Start Date, Contact Info) required in all onboarding letters through skill reuse

## When to Use
When generating an onboarding letter for any employee, regardless of attributes

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]

## Verification
Confirm sections A and B are present with correct field values in the final draft through skill reuse

## Constraints / Guardrails
- Must include exactly one copy of sections A and B via skill reuse
- Sections are always required regardless of employee attributes
- No conditional dependencies for inclusion
- No duplicate sections allowed
- Reuse reference must be used for foundational sections

## Output
Onboarding letter containing mandatory position/start date and contact information sections through skill reuse
