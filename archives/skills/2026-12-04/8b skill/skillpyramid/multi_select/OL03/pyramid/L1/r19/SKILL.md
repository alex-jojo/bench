---
name: multi-select-ol03-r19
description: |
  Onboarding letter section inclusion rules with reuse of foundational sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections for all cases.

## When to Use
When generating an onboarding letter for an employee with specific attributes (cohort_training, support_requested, etc.).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- Training requirements (cohort_training)
- Relocation support request (support_requested)
- Other task-specific attributes

## Workflow
1. [reuse skill: position-start-date-contact-info | when: any employee | provides: position/start date and contact info]
2. If `cohort_training` is true, write Section C (Training Session & Date)
3. If `support_requested` is true, write Section E (Relocation Contact & Deadline)
4. Handle other attribute-dependent sections as needed

## Verification
Confirm foundational sections are reused correctly and conditional sections are included based on attributes.

## Constraints / Guardrails
- Must reuse exactly one copy of position-start-date-contact-info
- Conditional sections only included when their attributes are true
- No duplicates allowed for any section

## Output
A complete onboarding letter with mandatory foundational sections and attribute-dependent sections as required
