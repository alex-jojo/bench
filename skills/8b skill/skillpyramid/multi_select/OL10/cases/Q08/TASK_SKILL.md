# Onboarding Section Selection for Employee with Relocation Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and relocation support status.

## Possible Strategies
1. Always include **Appointment (a)** for onboarding workflows.
2. Add **Referral Award (x)** when the employee has requested relocation support (`support_requested = true`) and is not moving cities (`cross_city_move = false`).
3. Include **Equipment Handover (d)** when relocation support is requested, regardless of `company_equipment`.
4. Add **Training Schedule (c)** if the employee requires training despite `cohort_training = false`.
5. Include **Anniversary Benefit (y)** if the employee starts on or after 2027-09-06 (assumed from the initial request).

## Retrieved Lessons
- **Appointment (a)** is always required for onboarding workflows.
- **Referral Award (x)** is required when `support_requested = true` and `cross_city_move = false`.
- **Equipment Handover (d)** is required when `support_requested = true`, regardless of `company_equipment`.
- **Training Schedule (c)** is included if the employee requires training, even if `cohort_training = false`.
- **Anniversary Benefit (y)** is required for employees starting on or after 2027-09-06.

## Execution Checklist
1. **Add Section (a)**: Always required for onboarding.
2. **Add Section (x)**: Required due to `support_requested = true` and `cross_city_move = false`.
3. **Add Section (d)**: Required due to `support_requested = true`.
4. **Add Section (c)**: Required if training is needed despite `cohort_training = false`.
5. **Add Section (y)**: Required if the employee starts on or after 2027-09-06.

## Cautions
- Avoid adding **Relocation Support (e)** when `cross_city_move = false`.
- **Remote Access (f)** is not required when `normally_remote = false`.
- Ensure no duplicate sections are added.
- Verify the start date for **Anniversary Benefit (y)** if it is not explicitly stated.

Current observations and environment feedback always override this skill.