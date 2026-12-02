---
name: multi-select-ol06-r05
description: |
  Section Inclusion Rules Based on Flags with Reuse of Core Employee Details
---

# Section Inclusion Rules Based on Flags

## Purpose
Determines which conditional sections to include in an onboarding letter based on employee attributes, reusing foundational employee details from a dedicated skill.

## When to Use
When preparing an onboarding letter and needing to include conditional sections based on employee attributes like relocation status, training requirements, or remote work status.

## Inputs / Expected Context
- `cross_city_move` (boolean): Indicates if the employee is moving cities
- `support_requested` (boolean): Indicates if relocation support was requested
- `cohort_training` (boolean): Indicates if the employee will attend cohort training
- `normally_remote` (boolean): Indicates if the employee usually works remotely
- `company_equipment` (boolean): Indicates if the company provides equipment

## Workflow
1. [reuse skill: core-employee-details | when: employee onboarding | provides: position, start date, contact details]
2. If `cross_city_move` is true and `support_requested` is true, include section e (relocation contact and deadline)
3. If `cohort_training` is true or `cross_city_move` is true, include section c (training session and date)
4. If `normally_remote` is true, include section d (access slot and benefit name)
5. Ensure no duplicate sections are added to the draft

## Verification
Confirm:
- Core employee details (a and b) are included via reuse
- Conditional sections (c, d, e) are present when their respective flags are true
- No duplicate sections exist in the draft

## Constraints / Guardrails
- Cannot include sections a or b outside of the reuse reference
- Conditional sections must only be included when their trigger flags are true
- Must not modify the structure of the core-employee-details skill

## Output
A complete onboarding letter containing:
- Mandatory sections a and b (position/start date, contact details) via reuse
- Conditional sections c, d, or e based on employee attributes
