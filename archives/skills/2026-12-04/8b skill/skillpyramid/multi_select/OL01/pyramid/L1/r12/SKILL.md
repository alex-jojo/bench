---
name: multi-select-ol01-r12
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  

## Purpose
Determines which sections to include in onboarding letters by reusing mandatory sections and delegating conditional logic to specialized skills.

## When to Use
- When generating an onboarding letter for any employee
- After verifying employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment)

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- Cohort training status (cohort_training)
- Cross-city move status (cross_city_move)
- Relocation support request (support_requested)
- Remote work status (normally_remote)
- Company equipment provision (company_equipment)

## Workflow
1. [reuse skill: position-start-date-contact-details | when: letter generation | provides: position/start date and contact details]
2. Delegate conditional section inclusion to specialized skills based on employee attributes

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse of position-start-date-contact-details
- Validate conditional sections are delegated to specialized skills
- Ensure no duplicate sections are added
- Confirm all fields match reference data exactly

## Constraints / Guardrails
- Always reuse position-start-date-contact-details for sections "a" and "b"
- Conditional sections must be handled by dedicated skills
- Do not modify reuse references or remove mandatory sections
- Fields must match reference data exactly

## Output
- A completed onboarding letter with mandatory sections "a" and "b" via reuse of position-start-date-contact-details, and conditional sections managed by specialized skills
