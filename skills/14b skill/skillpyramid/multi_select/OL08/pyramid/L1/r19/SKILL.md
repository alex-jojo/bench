---
name: multi-select-ol08-r19
description: |
  Provisional Skill: Section Inclusion Based on Flags and Uniqueness (Delegates to Shared Logic)
---

# Section Inclusion Based on Flags and Uniqueness

## Purpose
Delegate section inclusion evaluation to the shared logic skill while maintaining uniqueness constraints for onboarding letter generation.

## When to Use
During onboarding letter generation when verifying section inclusion rules and ensuring no duplicate sections are added to the draft.

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections
- [reuse skill: evaluate-flags-for-section-inclusion | when: flag evaluation needed | provides: required section list]

## Workflow
1. Use [reuse skill: evaluate-flags-for-section-inclusion] to determine required sections based on work order flags and policy rules
2. Validate no duplicate sections are added to the draft (R19: step 4 shows duplicates earn 0 reward)
3. Confirm sections a (position/start date) and b (contact info) are always included regardless of flags
4. Verify section e (relocation details) is only included when both cross_city_move and support_requested are true
5. Ensure section inclusion depends on at most two attributes per section as per policy constraints

## Verification
Confirm all required sections are included without duplicates by cross-referencing flag states with policy rules and checking draft for completeness using the shared evaluation logic.

## Constraints / Guardrails
- Sections must be determined strictly by policy rules and flag states
- No duplicate sections allowed in final draft
- Always-required sections (a, b) must be included regardless of flags
- Section inclusion depends on at most two attributes per section
- Must validate uniqueness after delegation to shared logic

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules, with strict uniqueness enforcement.
