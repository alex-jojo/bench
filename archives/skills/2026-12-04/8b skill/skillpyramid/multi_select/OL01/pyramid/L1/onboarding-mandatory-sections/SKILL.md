---
name: onboarding-mandatory-sections
description: |
  Provides the always-required sections for onboarding letters by reusing position-start-date-contact-details
---

# Onboarding Mandatory Sections

## Purpose
Delivers the foundational sections required in all onboarding letters through reuse of position-start-date-contact-details, ensuring essential information about the employee's position, start date, and contact details are included.

## When to Use
- When generating an onboarding letter for any employee, regardless of their attributes
- As a base for all onboarding letters before adding conditional sections

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address

## Workflow
[reuse skill: position-start-date-contact-details | when: base onboarding structure | provides: position/start date and contact details]

## Verification
- Confirm the reused skill's sections contain correct position and start date fields
- Confirm the reused skill's sections contain accurate contact name and email address

## Constraints / Guardrails
- These sections are always required and must be included in every onboarding letter
- Do not modify or omit these sections in any scenario
- Fields must match the reference data exactly

## Output
- A completed onboarding letter containing the mandatory sections "a" and "b" with correct field values
