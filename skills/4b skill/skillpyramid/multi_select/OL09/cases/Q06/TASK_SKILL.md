# Onboarding Sections for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on the employee's remote status and company policy.

## Possible Strategies
1. Check the `normally_remote` fact. If true, consider `f (Remote access)`.
2. Verify other sections are not required based on false flags.
3. Check for policy-driven requirements unrelated to the facts.

## Retrieved Lessons
- **multi-select-ol09-r19**: Sections depend on explicit facts (e.g., `cohort_training` or `company_equipment`).
- **multi-select-ol09-r11**: `Remote access (f)` may apply if `normally_remote` is true, but policy does not explicitly tie it.
- **multi-select-ol09-r17**: `Appointment (a)` is required for onboarding processes, even if not explicitly tied to facts.

## Execution Checklist
- **Check `normally_remote`**: True → consider `f (Remote access)`.
- **Check `cohort_training`**: False → `c (Training schedule)` is not required.
- **Check `company_equipment`**: False → `d (Equipment handover)` is not required.
- **Check `cross_city_move`**: False → `b (Onboarding contact)` is not required.
- **Check `support_requested`**: False → `e (Relocation support)` is not required.
- **Check `normally_remote`**: True → `a (Appointment)` is required for onboarding.

## Cautions
- Do not assume sections are required unless their facts are explicitly true.
- Policy overrides naming conventions (e.g., `Remote access (f)` may not be required even if `normally_remote` is true).
- Avoid adding untested or irrelevant sections (e.g., `x (Referral award)` or `y (Anniversary benefit)`).

Current observations and environment feedback always override this skill.