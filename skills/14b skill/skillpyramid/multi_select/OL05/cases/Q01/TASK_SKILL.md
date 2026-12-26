# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on five boolean facts and company policy.

## Possible Strategies
Use the five boolean facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine which catalog entries are required based on company policy. Each section must be evaluated independently against the facts and policy rules.

## Retrieved Lessons
- From multi-select-ol05-r20: Appointment (a) is required when cohort_training is true, and Remote access (f) is required when normally_remote is true. Equipment handover (d) is required when company_equipment is true. Relocation support (e) is excluded when support_requested is false.
- From multi-select-ol05-r01: Relocation support (e) is required when support_requested is true. Training schedule (c) is required when cohort_training is true. Appointment (a) is required with a start date. Equipment handover (d) may be included unconditionally. Remote access (f) may be included when normally_remote is false.
- From multi-select-ol05-r03: Appointment (a) and Onboarding contact (b) may be mandatory. Equipment handover (d) is required when company_equipment is true. Remote access (f) may be conditionally required.
- From multi-select-ol05-r04: Relocation support (e) is required when support_requested is true. Equipment handover (d) is required when company_equipment is true. Remote access (f) is required when normally_remote is true. Training schedule (c) is required when cohort_training is true.
- From multi-select-ol05-r15: Sections a, b, c, d, x, y may be universally required, even when facts don't directly link to them.

## Execution Checklist
1. Evaluate each catalog entry against the five facts:
   - **a (Appointment)**: Required if cohort_training is true or a start date is provided (not applicable here).
   - **b (Onboarding contact)**: No explicit rule; not required if no fact ties it to the request.
   - **c (Training schedule)**: Required if cohort_training is true (false here).
   - **d (Equipment handover)**: Required if company_equipment is true (false here).
   - **e (Relocation support)**: Excluded if support_requested is false (true here).
   - **f (Remote access)**: Required if normally_remote is true (false here).
   - **x (Referral award)**: No explicit rule; not required if no fact ties it to the request.
   - **y (Anniversary benefit)**: No explicit rule; not required if no fact ties it to the request.

2. Add sections only if they are explicitly required by the facts and policy. Do not assume requirements based on section names.

3. Submit when all required sections are added (none in this case, as all facts are false).

## Cautions
- Do not assume a section is required based on its name alone.
- Verify each section against the facts and policy rules.
- Avoid adding sections like x or y unless directly tied to the request.
- Ensure no sections are added if the facts do not support their inclusion.

Current observations and environment feedback always override this skill.