# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding sections that match required conditions. Prioritize fact-driven selections and avoid assumptions based on section names.

## Retrieved Lessons
- **multi-select-ol05-r20**: Relocation support (e) is excluded when support_requested is false. Equipment handover (d) is required when company_equipment is true. Appointment (a) is required when cohort_training is true.
- **multi-select-ol05-r04**: Relocation support (e) is required when support_requested is true. Equipment handover (d) is required when company_equipment is true. Remote access (f) is required when normally_remote is true. Training schedule (c) is required when cohort_training is true.
- **multi-select-ol05-r17**: Onboarding contact (b) is required when cross_city_move is true. Relocation support (e) is required when support_requested is true. Training schedule (c) is not required when cohort_training is false.

## Execution Checklist
1. Parse the work order's five facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
2. Check each catalog entry against policy rules:
   - **b (Onboarding contact)**: Required if cross_city_move is true.
   - **e (Relocation support)**: Required if support_requested is true.
   - **d (Equipment handover)**: Required if company_equipment is true.
   - **a (Appointment)**: Required if cohort_training is true.
   - **f (Remote access)**: Required if normally_remote is true.
   - **c (Training schedule)**: Required if cohort_training is true.
3. Add required section IDs incrementally using `add_section(section)`.
4. Submit when all required sections are selected using `submit()`.

## Cautions
- Do not assume section requirements based solely on name matches; strictly follow policy rules.
- Verify each catalog entry independently.
- Avoid duplicates or missing sections during submission.
- Sections like x (Referral award) and y (Anniversary benefit) are unrelated to the provided facts and should not be added unless explicitly justified by additional rules.

Current observations and environment feedback always override this skill.