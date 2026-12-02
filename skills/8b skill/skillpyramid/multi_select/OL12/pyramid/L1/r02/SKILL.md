---
name: multi-select-ol12-r02
description: |
  Section Inclusion Based on Employee Attributes with Shared Foundations
---

# Section Inclusion Based on Employee Attributes with Shared Foundations

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a shared skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes that determine section inclusion.

## Inputs / Expected Context
- Employee's position and start date (from shared skill)
- Employee's contact name and email address (from shared skill)
- Employee's attributes: `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `cohort_training` is true, include Section C (Training Session & Date)
3. If `cross_city_move` and `support_requested` are both true, include Section E (Relocation Contact & Deadline)
4. If `normally_remote` is true, include Section F (Access Slot)

## Verification
Confirm:
- Sections A and B are always present via shared skill
- Conditional sections (C, E, F) appear only when their respective attributes are true
- Section X is omitted entirely

## Constraints / Guardrails
- Must strictly follow attribute-based conditions for conditional sections
- Cannot include Section X under any circumstances
- Shared sections (A/B) must be sourced from the always-required-sections skill

## Output
An onboarding letter containing:
- Mandatory Position & Start Date (Section A)
- Mandatory Contact Info (Section B)
- Conditional sections C, E, or F based on employee attributes
