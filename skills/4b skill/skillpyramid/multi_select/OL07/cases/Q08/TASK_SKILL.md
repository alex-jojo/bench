# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. Check the `support_requested` flag. If true, include section `e` (Relocation support).
2. Verify other relevant flags (cohort_training, company_equipment, cross_city_move, normally_remote) and map them to required sections per policy.
3. Prioritize sections explicitly tied to true flags, such as `support_requested`.

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true.
- **Appointment (a)** may be relevant for onboarding logistics, but its inclusion depends on policy interpretations not strictly tied to facts.
- **Training schedule (c)** and **Equipment handover (d)** are only required if their respective flags are true.

## Execution Checklist
- **Check `support_requested`:** If true, add `e`.
- **Check `cohort_training`:** If true, add `c`.
- **Check `company_equipment`:** If true, add `d`.
- **Check `cross_city_move`:** If true, add `e` (if not already added).
- **Check `normally_remote`:** If true, add `f`.

## Cautions
- Policy may override literal flag interpretations; always verify against explicit requirements.
- Avoid adding sections not explicitly tied to true flags (e.g., `a`, `x`, `y`).
- Ensure no duplicates or missing requirements in the final draft.