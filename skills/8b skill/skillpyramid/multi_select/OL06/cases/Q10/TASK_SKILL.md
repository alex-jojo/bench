# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact)
2. Add section c (Training schedule) if cohort_training is true
3. Add section d (Equipment handover) if company_equipment is true OR cross_city_move is true
4. Add section e (Relocation support) if support_requested is true OR cross_city_move is true
5. Add section x (Referral award) always

## Retrieved Lessons
- Always include sections a and b for all onboarding workflows
- Training schedule (c) is required when cohort_training is true
- Equipment handover (d) is required for cross-city moves
- Relocation support (e) is required for cross-city moves or requested support
- Referral award (x) is always included

## Execution Checklist
- Add section a (Appointment) - always required
- Add section b (Onboarding contact) - always required
- Add section c (Training schedule) - cohort_training is true
- Add section d (Equipment handover) - cross_city_move is true
- Add section e (Relocation support) - support_requested is true
- Add section x (Referral award) - always required

## Cautions
- Do not include sections based solely on names; strictly follow policy dependencies
- Verify all sections match the specified conditions in the employee's attributes
- Always include section x (Referral award) regardless of other factors

Current observations and environment feedback always override this skill.