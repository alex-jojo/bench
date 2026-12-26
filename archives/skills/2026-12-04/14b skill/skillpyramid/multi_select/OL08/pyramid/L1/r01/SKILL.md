---
name: multi-select-ol08-r01
description: |
  Onboarding Section Inclusion Rules (Delegated Evaluation)
---

# Onboarding Section Inclusion Rules

## Purpose
Delegate evaluation of work order attribute flags against section inclusion policies to the shared atomic skill `evaluate-flags-for-section-inclusion`, which determines required sections for the onboarding letter.

## When to Use
During onboarding letter generation when evaluating which sections to include based on the employee's work order attributes and predefined inclusion policies.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Reference to the shared skill `evaluate-flags-for-section-inclusion` for policy evaluation

## Workflow
1. [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: required section list]
2. Confirm output includes sections a (position/start date) and b (contact info) as always-required per policy
3. Verify alignment with observed inclusion patterns (e.g., section e triggered by cross_city_move or support_requested)
4. Cross-reference draft sections with policy rules to ensure completeness

## Verification
Validate that the reused skill's output matches expected section inclusions (a, b always present; e triggered by cross_city_move/support_requested; c by cohort_training; d by company_equipment; f by normally_remote) without duplicates.

## Constraints / Guardrails
- Section inclusion logic is strictly delegated to `evaluate-flags-for-section-inclusion`
- Always-required sections (a, b) must be included regardless of flag states
- No duplicate sections allowed in final draft
- Section inclusion depends on at most two attributes per section

## Output
List of required section IDs (a, b, c, d, e, f) determined via the shared evaluation skill, with fields populated from the work order based on evaluated flag states and inclusion rules.
