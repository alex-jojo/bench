# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee attributes and company policy.

## Possible Strategies
1. Map each catalog entry to policy rules using explicit fact dependencies
2. Check for required sections based on 0-2 facts per section
3. Avoid assumptions based on semantic name matching

## Retrieved Lessons
- From multi-select-ol07-r02: Relocation support (e) is required when support_requested is true
- From multi-select-ol07-r06: Appointment (a) is required when both support_requested and cross_city_move are true
- From multi-select-ol07-r07: Training schedule (c) is required when cohort_training is true
- From multi-select-ol07-r14: Equipment handover (d) may be required regardless of company_equipment status
- From multi-select-ol07-r16: Onboarding contact (b) is always required for new hires

## Execution Checklist
1. Check if Appointment (a) is required: 
   - When support_requested = true AND cross_city_move = true (from r06)
2. Check if Training schedule (c) is required:
   - When cohort_training = true (from r07)
3. Check if Relocation support (e) is required:
   - When support_requested = true AND cross_city_move = true (from r02)
4. Check if Equipment handover (d) is required:
   - When company_equipment = true (from r02), but this is false in current case
5. Check if Onboarding contact (b) is required:
   - Always required for new hires (from r14)
6. Check if Referral award (x) is required:
   - Only when cross_city_move = true (from r06), but this may be an unconfirmed rule

## Cautions
- Do not assume section requirements based on semantic name similarity (e.g., "relocation support" ≠ support_requested)
- Some sections (like d) may have conflicting rules across different trajectories
- Always verify against policy and facts for new cases, as single examples cannot establish universal rules

Current observations and environment feedback always override this skill.