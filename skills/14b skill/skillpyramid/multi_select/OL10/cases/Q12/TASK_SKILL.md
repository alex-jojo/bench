# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding work order sections based on employee attributes and company policy rules

## Possible Strategies
Evaluate each catalog entry against the five defined facts using policy rules that may not align with intuitive expectations. Each section may depend on 0-2 facts, requiring independent verification.

## Retrieved Lessons
- **onboarding-section-selection-logic**: Abstract pattern for conditional selection based on employee attributes
- **onboarding-section-selection-policy**: Policy-driven conditional logic for section selection
- **multi-select-ol10-r19**: Provisional skill for handling cross-city move and equipment dependencies

## Execution Checklist
1. **Relocation Support (e)**: Required if `support_requested = true` (regardless of `cross_city_move`). Add "e" to draft.
2. **Equipment Handover (d)**: Required if `company_equipment = true`. Add "d" to draft.
3. **Appointment (a)** and **Onboarding Contact (b)**: Always required for all onboarding workflows. Add "a" and "b" to draft.
4. **Training Schedule (c)**: Not required when `cohort_training = false`. Since `cohort_training = true`, evaluate if policy explicitly requires "c" (no evidence in current facts, so skip).
5. **Remote Access (f)**: Not required when `normally_remote = false`. Since `normally_remote = true`, no explicit policy link to "f" (skip).
6. **Referral Award (x)** and **Anniversary Benefit (y)**: No direct dependency on given facts (skip).

## Cautions
- Do not assume section requirements based on name matching; strictly follow policy rules.
- Verify each section independently against facts.
- Avoid adding sections not explicitly supported by the five facts and policy.

Current observations and environment feedback always override this skill.