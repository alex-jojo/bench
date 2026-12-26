---
name: evaluate-flags-for-section-inclusion
description: |
  Evaluate work order flags against predefined section inclusion rules to determine required sections for the onboarding letter
---

# Evaluate Flags for Section Inclusion

## Purpose
Determine which onboarding letter sections are required based on attribute flags (cross_city_move, support_requested, normally_remote, etc.) and predefined inclusion policies.

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
1. Check if `cross_city_move` is true → include section e (relocation details)
2. Check if `support_requested` is true → include section e (relocation details)
3. Check if `normally_remote` is true → include section f (access slot)
4. Check if `cohort_training` is true → include section c (training details)
5. Check if `company_equipment` is true → include section d (equipment issuance)
6. Always include sections a (position/start date) and b (contact info)
7. Validate no duplicate sections are added
8. Compile final list of required sections

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules.
