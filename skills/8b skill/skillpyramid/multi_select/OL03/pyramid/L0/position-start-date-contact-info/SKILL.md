---
name: position-start-date-contact-info
description: |
  Provides foundational sections A and B for onboarding letters: Position/Start Date and Contact Info
---

# Position/Start Date and Contact Info

## Purpose
Delivers foundational sections (Position & Start Date, Contact Info) required in all onboarding letters

## When to Use
When generating an onboarding letter for any employee, regardless of attributes

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address

## Workflow
1. [reuse skill: position-start-date-contact-info | when: Position/Start Date and Contact Info required | provides: Mandatory sections A and B]
2. Write Section A (Position & Start Date) with the employee's position name and start date
3. Write Section B (Contact Info) with the employee's contact name and email address

## Verification
Confirm sections A and B are present with correct field values in the final draft

## Constraints / Guardrails
- Must include exactly one copy of sections A and B
- Sections are always required regardless of employee attributes
- No conditional dependencies for inclusion
- No duplicate sections allowed

## Output
Onboarding letter containing mandatory position/start date and contact information sections
