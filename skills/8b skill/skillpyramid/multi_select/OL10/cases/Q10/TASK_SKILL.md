# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Check if `cohort_training` is true (requires section c)
2. Verify `cross_city_move` and `support_requested` (requires section e)
3. Confirm if onboarding contact is needed for cross-city moves (requires section b)
4. Validate against policy rules for equipment and remote access

## Retrieved Lessons
- Relocation support (e) is required when `support_requested` is true and `cross_city_move` is true
- Training schedule (c) is required when `cohort_training` is true
- Onboarding contact (b) is required for `cross_city_move`
- Appointment (a) is always required for onboarding

## Execution Checklist
- Check draft for existing sections
- Add section **c** if `cohort_training` is true
- Add section **e** if `support_requested` and `cross_city_move` are true
- Add section **b** if `cross_city_move` is true
- Add section **a** as it is always required
- Submit when all required sections are added

Cautions: Verify policy rules before adding sections. Do not assume requirements based on section names alone.