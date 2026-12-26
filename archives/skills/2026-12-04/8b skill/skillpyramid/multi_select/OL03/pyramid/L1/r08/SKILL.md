---
name: multi-select-ol03-r08
description: |
  Provisional Skill: Section Inclusion Rules Based on Employee Attributes
---

# Provisional Skill: Section Inclusion Rules Based on Employee Attributes

## Purpose
Determines which conditional sections to include in onboarding letters based on employee attributes

## When to Use
When generating an onboarding letter with conditional sections based on employee attributes

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, company_equipment, support_requested, normally_remote
- Section content values for conditional sections

## Workflow
[reuse skill: position-start-date-contact-info | when: always | provides: position/start date and contact info]  
1. Write Section "c" (Training Details) with the training session and date if `cohort_training` is true  
2. Write Section "d" (Handover Details) with the handover method and date if `cross_city_move` is true

## Verification
Confirm sections "c" and "d" are included based on attribute values, and sections "a" and "b" are properly delegated to position-start-date-contact-info

## Constraints / Guardrails
- Must use reuse reference for foundational sections "a" and "b"
- Conditional sections "c" and "d" only included when attributes are true
- No duplicate sections allowed
- Maintain exact section ID formatting from catalog
- Ensure field values match current work order values

## Output
Onboarding letter with mandatory sections "a" and "b" via reuse, and conditional sections "c" and "d" based on employee attributes
