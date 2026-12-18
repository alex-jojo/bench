# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Always include Appointment (a) and Onboarding contact (b) as mandatory sections.
2. Add Training schedule (c) when cohort_training is true.
3. Include Equipment handover (d) only if company_equipment is true.
4. Add Relocation support (e) if cross_city_move or support_requested is true.
5. Include Remote access (f) when normally_remote is true.
6. Avoid adding sections without explicit policy linkage to the facts.

## Retrieved Lessons
- Appointment (a) and Onboarding contact (b) are always required.
- Training schedule (c) is required when cohort_training is true.
- Equipment handover (d) depends on company_equipment being true.
- Relocation support (e) requires cross_city_move or support_requested to be true.
- Remote access (f) is needed when normally_remote is true.
- Referral award (x) and Anniversary benefit (y) lack explicit policy linkage to the facts.

## Execution Checklist
1. Add "a" (Appointment) - Always required
2. Add "b" (Onboarding contact) - Always required
3. Check if cohort_training is true (current value: true) - Add "c" (Training schedule)
4. Check if company_equipment is true (current value: false) - Skip "d" (Equipment handover)
5. Check if cross_city_move or support_requested is true (current values: false, false) - Skip "e" (Relocation support)
6. Check if normally_remote is true (current value: false) - Skip "f" (Remote access)
7. Verify no other sections have policy linkage to the facts - Skip "x" (Referral award) and "y" (Anniversary benefit)

## Cautions
- Do not assume section requirements based on name similarity
- Verify all conditions against policy rules
- Ensure no duplicate or missing section IDs
- Avoid adding sections without explicit policy linkage to the facts

Current observations and environment feedback always override this skill.