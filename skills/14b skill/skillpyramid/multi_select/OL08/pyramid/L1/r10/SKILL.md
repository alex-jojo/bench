---
name: multi-select-ol08-r10
description: |
  Evaluate work order flags against section inclusion rules using shared logic
---

# Evaluate Flags for Section Inclusion (Provisional)

## Purpose
Determine required sections for onboarding letters by reusing standardized flag evaluation logic

## When to Use
During onboarding letter generation when evaluating section requirements based on work order attributes

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections
- [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: section inclusion list]

## Workflow
1. Reuse the evaluate-flags-for-section-inclusion skill to get the list of required sections
2. Validate that required sections align with policy rules (e.g., exclude section e when cross_city_move is false)
3. Verify that all mandatory sections (a, b) are included
4. Confirm no duplicate sections are added
5. Document any discrepancies between policy expectations and actual section inclusions

## Verification
Cross-reference the reused skill's output with policy rules to ensure:
- Section e is excluded when cross_city_move: false
- Section x is excluded unless referral-specific flags are true
- Sections for company_equipment: true are properly included

## Constraints / Guardrails
- Must use the standardized flag evaluation logic from the shared skill
- Maintain policy-specific validation checks for edge cases
- Ensure no duplicate sections in final draft

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, validated against policy rules using the shared evaluation logic
