# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with cohort training.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as mandatory baseline sections
2. Add section c (Training schedule) explicitly because cohort_training is true
3. Include section x (Referral award) as a policy-mandated section regardless of other attributes
4. Exclude sections d, e, f, and y as they do not meet their respective conditional requirements

## Retrieved Lessons
- **Always include a (Appointment)**: Required for all onboarding processes (confirmed by multiple skills)
- **Always include b (Onboarding contact)**: Mandatory for all new hires (confirmed by multiple skills)
- **Add c (Training schedule)**: Directly tied to cohort_training being true
- **Always include x (Referral award)**: Policy requires this section regardless of other attributes
- **Exclude d (Equipment handover)**: company_equipment is false and cross_city_move is false
- **Exclude e (Relocation support)**: support_requested is false and cross_city_move is false
- **Exclude f (Remote access)**: normally_remote is false
- **Exclude y (Anniversary benefit)**: No policy link to the provided facts

## Execution Checklist
1. Add section a (Appointment) - Required for all onboarding
2. Add section b (Onboarding contact) - Mandatory for all new hires
3. Add section c (Training schedule) - cohort_training is true
4. Add section x (Referral award) - Policy mandates this section
5. Verify no other sections meet their conditional requirements

## Cautions
- Do not include sections based on name similarity alone
- Always verify conditional requirements before adding sections
- The policy explicitly requires sections a, b, and x regardless of other attributes
- The task failure in previous trajectories was due to including unneeded sections (d, e, f, y)

Current observations and environment feedback always override this skill.