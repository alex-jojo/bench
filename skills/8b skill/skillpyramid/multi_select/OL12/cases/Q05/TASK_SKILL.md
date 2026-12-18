# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes while ensuring mandatory appointment inclusion through policy-based rules.

## Possible Strategies
1. Prioritize mandatory sections (e.g., Appointment) using policy rules
2. Evaluate conditional dependencies (e.g., cohort training → Training schedule)
3. Verify remote work requirements (e.g., Remote access)

## Retrieved Lessons
- Mandatory section 'a' (Appointment) is always required
- Section 'c' (Training schedule) is required when cohort_training = true
- Section 'f' (Remote access) is required when normally_remote = true
- Section 'd' (Equipment handover) is only required when company_equipment = true
- Section 'e' (Relocation support) is only required when cross_city_move = true and support_requested = true

## Execution Checklist
1. Add section 'a' (Appointment) - mandatory
2. Check if cohort_training = true → add 'c' (Training schedule)
3. Check if normally_remote = true → add 'f' (Remote access)
4. Verify no other sections are required based on current facts

## Cautions
- Do not add sections not explicitly required by policy
- Verify all conditions against current facts
- Avoid adding untested sections like 'x' (Referral award) or 'y' (Anniversary benefit)

Current observations and environment feedback always override this skill.