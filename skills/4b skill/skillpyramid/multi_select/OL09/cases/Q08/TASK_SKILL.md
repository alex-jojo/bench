# Onboarding Sections Based on Support

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and company policy, ensuring no duplicates or missing sections.

## Possible Strategies
1. Check if `support_requested` is true. If so, include `e (Relocation support)`.
2. Verify other sections based on specific facts (e.g., `cohort_training`, `company_equipment`).
3. Avoid assuming requirements based solely on option names; verify against explicit facts and policy.

## Retrieved Lessons
- **multi-select-ol09-r19**: `support_requested` being true mandates `e (Relocation support)`.
- **multi-select-ol09-r11**: `cohort_training` and `company_equipment` directly determine `c` and `d`, but they are false here.
- **multi-select-ol09-r04**: `cross_city_move` being false excludes `b (Onboarding contact)`.

## Execution Checklist
- **Check `support_requested`**: True → Add `e`.
- **Check `cohort_training`**: False → Do not add `c`.
- **Check `company_equipment`**: False → Do not add `d`.
- **Check `cross_city_move`**: False → Do not add `b`.
- **Check `normally_remote`**: False → Do not add `f`.
- **Check other sections**: No evidence for `x` or `y`.

## Cautions
- Do not assume section requirements based solely on option names; verify against explicit facts and policy.
- Ensure no duplicates or missing sections when submitting.
- Current observations and environment feedback always override this skill.