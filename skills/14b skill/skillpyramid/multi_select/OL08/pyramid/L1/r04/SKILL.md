---
name: multi-select-ol08-r04
description: |
  Apply shared section inclusion logic to onboarding letters using [reuse skill: evaluate-flags-for-section-inclusion | when: attribute evaluation | provides: section inclusion rules]
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determine required sections for onboarding letters by applying shared flag evaluation logic to this specific context

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: attribute evaluation | provides: section inclusion rules]
2. Validate no duplicate sections are added
3. Compile final list of required sections based on shared evaluation output

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section
- Section f (access slot) requires strict field validation as data errors will fail task even if section is correctly added

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules via shared evaluation logic
