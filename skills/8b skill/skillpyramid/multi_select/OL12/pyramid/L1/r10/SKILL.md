---
name: multi-select-ol12-r10
description: |
  Skill: Onboarding Section Selection Based on Employee Attributes
---

# Skill: Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes using policy-driven rules.

## When to Use
- When determining mandatory sections for new employee onboarding
- When evaluating conditional requirements based on employee facts

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment
- Onboarding workflow context

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
1. Automatically adds section 'a' (Appointment) to the onboarding draft
2. Evaluate conditional requirements for other sections based on employee facts
3. Verify against policy constraints and unresolved dependencies

## Verification
- Confirm section 'a' is automatically included
- Validate other sections against their respective conditions

## Constraints / Guardrails
- Cannot override inclusion of section 'a'
- Must follow documented policies for conditional sections
- Respects unresolved dependencies for sections like 'x' and 'e'

## Output
- Onboarding draft with mandatory 'a' section
- Conditional sections based on employee attributes
