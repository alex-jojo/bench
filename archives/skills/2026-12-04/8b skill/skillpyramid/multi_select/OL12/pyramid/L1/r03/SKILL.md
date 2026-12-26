---
name: multi-select-ol12-r03
description: |
  Section Inclusion Rules Based on Employee Attributes with Reused Mandatory Sections
---

# Multi-Select OL12 R03: Section Inclusion Rules Based on Employee Attributes

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing mandatory foundational sections from a shared skill.

## When to Use
When generating an onboarding letter for an employee with attributes that determine section requirements.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- Boolean attributes: cohort_training, company_equipment, support_requested, normally_remote, cross_city_move

## Workflow
[reuse skill: always-required-sections | when: onboarding letter generation | provides: Position & Start Date, Contact Info]

1. If `cohort_training` is true, include Section C (Training Session & Date)
2. If `company_equipment` is true, include Section D (Handover Method & Date)
3. If `support_requested` is true, include Section E (Relocation Contact & Deadline)
4. If `normally_remote` is true, include Section F (Access Slot)
5. Note: Section A and B are always included via the reused skill

## Verification
Confirm:
- Sections A and B are present with correct field values from the reused skill
- Conditional sections (C-F) are included exactly when their attributes are true
- No duplicate sections or missing required fields

## Constraints / Guardrails
- Must delegate Section A/B to the always-required-sections skill
- Conditional sections may only depend on up to two attributes
- Cannot override the mandatory inclusion of Sections A and B
- Must preserve attribute-based conditional logic for other sections

## Output
A complete onboarding letter containing:
- Always-required Sections A (Position & Start Date) and B (Contact Info)
- Conditional sections C-F based on employee attributes
