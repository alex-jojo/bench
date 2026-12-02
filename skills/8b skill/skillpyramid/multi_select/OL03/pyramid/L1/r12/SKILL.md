---
name: multi-select-ol03-r12
description: |
  Onboarding letter with conditional sections for support and remote work using shared foundational sections
---

# Onboarding Letter with Conditional Sections

## Purpose
Generates an onboarding letter containing foundational sections (Position & Start Date, Contact Info) from a shared skill, plus conditional sections for support requests and remote work status.

## When to Use
When creating an onboarding letter for an employee with specific attributes that require additional sections beyond foundational information.

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- Boolean flags for `support_requested` and `normally_remote`

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]
1. If `support_requested` is true, write Section E (Relocation Support)
2. If `normally_remote` is true, write Section F (Remote Work Details)

## Verification
Confirm sections A and B are provided by the reused skill with correct field values. Sections E and F must appear exactly when their respective flags are true. No duplicate sections allowed.

## Constraints / Guardrails
- Must include exactly one copy of sections A and B via reuse
- Conditional sections E and F are only added when their flags are true
- No duplicate sections allowed in the final draft
- Inputs must include all fields from the reused skill plus conditional flags

## Output
A complete onboarding letter with mandatory foundational sections from the shared skill and conditional sections based on employee attributes
