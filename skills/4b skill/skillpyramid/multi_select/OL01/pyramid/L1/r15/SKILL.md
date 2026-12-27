---
name: multi-select-ol01-r15
description: |
  Onboarding section selection based on employee facts
---

# Onboarding Section Selector

## Purpose
Select onboarding sections based on employee facts and policy requirements.

## When to Use
When determining which onboarding sections to add for an employee based on their specific circumstances.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)
- start_date (date)

## Workflow
[reuse skill: onboarding-requirements | when: employee facts are provided | provides: section selection based on policy]

## Verification
Confirm that the selected sections match the employee's facts and policy guidelines.

## Constraints / Guardrails
- Only add sections when their corresponding fact is true
- Do not include untested or unverified sections
- Follow the company's fixed policy for section application

## Output
A set of section IDs (a, c, d, f) that should be added based on the employee's facts and policy requirements.
