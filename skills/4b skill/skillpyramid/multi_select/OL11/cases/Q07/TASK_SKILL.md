# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check for cross-city move requirements
2. Identify onboarding contact needs
3. Validate sections based on training and equipment policies

## Retrieved Lessons
- "multi-select-ol11-r17" - Onboarding contact (b) and appointment (a) required for cross-city move
- "multi-select-ol11-r12" - Appointment (a) required for welcome letter
- "multi-select-ol11-r19" - Training schedule (c) required regardless of cohort attendance

## Execution Checklist
1. Check cross_city_move: true → require onboarding contact (b) and appointment (a)
2. Check support_requested: false → exclude relocation support (e)
3. Check company_equipment: false → exclude equipment handover (d)
4. Check normally_remote: false → exclude remote access (f)
5. Check cohort_training: false → exclude training schedule (c) unless policy requires it
6. Check for untested possibilities (x, y) → exclude unless explicitly required

## Cautions
- Relocation support (e) excluded due to cross_city_move: false and support_requested: false
- Remote access (f) not required for onboarding letter
- Equipment handover (d) not needed with company_equipment: false
- Training schedule (c) excluded unless policy explicitly requires it
- Referral award (x) and anniversary benefit (y) are untested and not directly related to current onboarding needs

Current observations and environment feedback always override this skill.