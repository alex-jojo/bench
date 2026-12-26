---
name: multi-select-ol03-r01
description: |
  Onboarding Letter Section Inclusion Rules with Reuse
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Provides rules for including mandatory and conditional sections in onboarding letters using reusable components

## When to Use
When generating an onboarding letter with required sections A (Position/Start Date) and B (Contact Info) as foundational elements, and conditional sections based on employee attributes

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- Training session and date (if applicable)
- Handover method and date (if applicable)
- Access slot (if applicable)
- Relocation support details (if applicable)
- Company equipment details (if applicable)

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]
1. Write Section C (Training Session & Date) with the employee's training session and date if `cohort_training` is true
2. Write Section D (Handover Method & Date) with the employee's handover method and date if `normally_remote` is true
3. Write Section F (Access Slot) with the employee's access slot if `normally_remote` is true
4. Write Section E (Relocation Support) with the employee's relocation support details if `support_requested` is true
5. Write Section G (Company Equipment) with the employee's company equipment details if `cross_city_move` is true

## Verification
Confirm all required sections are present with correct field values in the final draft. Verify that sections A and B are delegated to the position-start-date-contact-info skill.

## Constraints / Guardrails
- Must include exactly one copy of each required section
- Sections A and B are required regardless of employee attributes
- Conditional sections (C, D, E, F, G) depend on specific flags
- No duplicate sections allowed
- Reuse reference must be used for mandatory sections
