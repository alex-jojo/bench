---
name: section-inclusion-rules-based-on-flags
description: |
  Determines section inclusion in onboarding letters using flag-based rules, delegating foundational sections to a shared skill.
---

# Section Inclusion Rules Based on Flags

## Purpose
Applies flag-based logic to include sections in onboarding letters, delegating mandatory sections to a shared skill.

## When to Use
- When generating an onboarding letter with conditional section requirements.
- When flag values (cohort_training, company_equipment, normally_remote) influence section inclusion.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, normally_remote, cross_city_move, support_requested.
- Reference data for all sections, including always-required sections a and b.

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational sections needed | provides: Position & Start Date, Contact Name & Email]
2. If `cohort_training` is true, include section "c" (Training Session & Date).
3. If `company_equipment` is true, include section "d" (Handover Method & Date).
4. If `normally_remote` is true, include section "f" (Access Slot).
5. Validate no duplicates and ensure all conditional sections align with flag states.

## Verification
- Confirm sections a and b are included via reuse with correct data.
- Validate conditional sections (c, d, f) appear only when their respective flags are true.
- Ensure no extra sections or missing required elements.

## Constraints / Guardrails
- Sections a and b must be included exactly once via reuse; duplicates invalidate the draft.
- Conditional sections may only appear when their flags are true.
- This skill does not handle sections x, e, or g due to unresolved rules.

## Output
- A completed onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes.
