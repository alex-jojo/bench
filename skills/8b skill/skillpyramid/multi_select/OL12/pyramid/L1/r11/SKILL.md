---
name: multi-select-ol12-r11
description: |
  Onboarding Letter Section Inclusion Rules with Shared Foundations
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing mandatory foundational sections.

## When to Use
When generating an onboarding letter for an employee with known attributes (support_requested, normally_remote, cross_city_move, cohort_training, company_equipment).

## Inputs / Expected Context
- Employee attributes: support_requested, normally_remote, cross_city_move, cohort_training, company_equipment
- Reference data for conditional sections (e.g., relocation details, access slots, handover info)

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `support_requested` is true, include Section e with relocation details
3. If `normally_remote` is false, include Section f with access slot
4. If `cross_city_move` is false, include Section d with handover details

## Verification
Confirm mandatory sections a/b are present via reuse, and conditional sections e/f/d appear only when their attributes are true.

## Constraints / Guardrails
- Cannot omit mandatory sections a/b
- Conditional sections must match exact attribute values
- No duplicate sections allowed

## Output
Onboarding letter with Position/Start Date and Contact Info always included, plus conditional sections based on employee attributes
