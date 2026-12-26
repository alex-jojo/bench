---
name: multi-select-ol08-r02
description: |
  Onboarding Section Inclusion Rules using shared evaluation logic
---

# Onboarding Section Inclusion Rules

## Purpose
Determine required sections for the onboarding letter by reusing shared logic to evaluate work order flags against predefined inclusion policies.

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: evaluating onboarding sections | provides: section inclusion determination]
2. Validate no duplicate sections are added based on the shared evaluation result
3. Confirm sections a (position/start date) and b (contact info) are included as required

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness, leveraging the shared skill's verification process.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states via the shared evaluation logic
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section as enforced by the shared skill

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules via the shared evaluation skill.
