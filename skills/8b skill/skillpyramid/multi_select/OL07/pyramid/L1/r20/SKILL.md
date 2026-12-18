---
name: onboarding-section-selector
description: |
  Identifies required onboarding sections using attribute-based rules while reusing mandatory appointment logic
---

# Onboarding Section Selector

## Purpose
Identifies required onboarding sections using attribute-based rules while reusing the mandatory appointment logic.

## When to Use
When selecting onboarding sections based on employee attributes like relocation requests and equipment needs.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, support_requested, cross_city_move, normally_remote

## Workflow
[reuse skill: appointment-required | when: mandatory onboarding | provides: appointment section "a"]
1. If support_requested is true, add section "e" (Relocation support)
2. If company_equipment is true, add section "d" (Equipment handover)
3. Exclude section "f" (Remote access) when normally_remote is false
4. Do not include sections "x" or "y" without explicit policy triggers

## Verification
Confirm section "a" is present and other sections match attribute conditions.

## Constraints / Guardrails
- Must always include section "a" through reused skill
- Cannot override mandatory appointment logic
- Only add sections with explicit policy triggers

## Output
Onboarding draft containing required sections based on employee attributes
