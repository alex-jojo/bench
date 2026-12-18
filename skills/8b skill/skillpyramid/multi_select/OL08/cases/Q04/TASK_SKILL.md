# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy rules.

## Possible Strategies
1. Always add Appointment (a) and Onboarding contact (b)
2. Add Training schedule (c) when cohort_training is true
3. Add Equipment handover (d) when company_equipment is true
4. Skip Relocation support (e) when support_requested is false
5. Skip Remote access (f) when normally_remote is false

## Retrieved Lessons
- Appointment (a) and Onboarding contact (b) are always required
- Training schedule (c) is required when cohort_training is true
- Equipment handover (d) is required when company_equipment is true
- Relocation support (e) is only required if support_requested is true
- Remote access (f) is only required if normally_remote is true

## Execution Checklist
1. add_section("a") - Appointment (always required)
2. add_section("b") - Onboarding contact (always required)
3. add_section("c") - Training schedule (cohort_training is true)
4. add_section("d") - Equipment handover (company_equipment is true)
5. submit() - Finalize selection

## Cautions
- Do not add sections without explicit policy justification
- Verify all facts before adding sections
- Avoid adding untested sections like x and y
- Ensure no duplicates or missing required sections

Current observations and environment feedback always override this skill.