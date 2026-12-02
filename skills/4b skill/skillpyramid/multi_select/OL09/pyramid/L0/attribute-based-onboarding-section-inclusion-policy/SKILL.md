---
name: attribute-based-onboarding-section-inclusion-policy
description: |
  High-level policy for determining required onboarding letter sections based on employee attributes
---

# Attribute-Based Onboarding Section Inclusion Policy

## Purpose
Guides the inclusion of onboarding letter sections based on employee attributes, ensuring sections are added only when required by policy or explicit attributes.

## When to Use
When determining which onboarding letter sections to include based on employee attributes like cross-city move, normally remote, cohort training, etc.

## Inputs / Expected Context
- Employee attributes: cross_city_move, normally_remote, cohort_training, support_requested, company_equipment
- Reference catalog of onboarding sections and their required fields

## Workflow
1. Evaluate each employee attribute against predefined inclusion rules
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (training, relocation, handover)
   - Conditional inclusion based on up to two attributes
3. [reuse skill: multi-select-ol09-r20 | when: normally_remote | provides: access_slot]
4. Validate that each section is included exactly once with correct field values
5. Exclude sections not required by attributes or policy

## Verification
- All required sections are included exactly once
- No duplicate sections
- All field values match reference data
- Sections are included only when mandated by attributes or policy

## Constraints / Guardrails
- No duplicate sections allowed
- Sections are only included when explicitly required by attributes
- Field values must match reference data
- Policy prioritizes attribute-based inclusion over optional sections

## Output
List of onboarding sections included in the letter, determined by employee attributes and policy rules
