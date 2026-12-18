---
name: multi-select-ol12-r18
description: |
  Selects onboarding sections based on employee attributes with mandatory appointment inclusion
---

# Skill: Onboarding Section Selection Based on Employee Conditions

## Purpose
Selects onboarding sections based on employee attributes using defined rules and policy dependencies, ensuring mandatory appointment inclusion.

## When to Use
- When processing an onboarding work order with employee attributes
- When determining required sections for new hires

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, company_equipment, normally_remote, cohort_training
- Onboarding workflow context

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]

1. Add **Relocation Support (e)** if `cross_city_move = true` (evidence: employee is relocating)
2. Add **Equipment Handover (d)** if `cross_city_move = true` (evidence: relocation requires equipment handover)
3. Add **Remote Access (f)** if `normally_remote = false` and `cross_city_move = true` (evidence: on-site employee relocating)
4. Add **Anniversary Benefit (y)** as default inclusion (evidence: consistently added without conditions)
5. Exclude **Training Schedule (c)** when `cohort_training = true` but `cross_city_move = true` (evidence: prioritizes relocation sections)

## Verification
- Confirm mandatory 'a' section is present via reuse reference
- Validate conditional sections against attribute values
- Ensure excluded sections are not included

## Constraints / Guardrails
- Cannot override mandatory 'a' section
- Conditional rules must align with policy evidence
- Default inclusions (like 'y') must be justified by policy

## Output
- Onboarding sections selected based on employee attributes and policy rules
