# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city moves, cohort training, company equipment, remote work, and relocation support requests.

## Possible Strategies
1. Add mandatory Appointment (a) for cross-city moves
2. Include Training schedule (c) for cohort training
3. Add Equipment handover (d) for company equipment
4. Include Relocation support (e) for cross-city moves with support requests
5. Add Remote access (f) for normally remote employees

## Retrieved Lessons
- **Mandatory Appointment (a):** Required for cross-city moves (confirmed by multiple skills)
- **Training schedule (c):** Added when cohort_training = true
- **Equipment handover (d):** Required when company_equipment = true
- **Relocation support (e):** Required for cross_city_move = true and support_requested = true
- **Remote access (f):** Required when normally_remote = true

## Execution Checklist
1. add_section("a") - Mandatory for cross-city moves
2. add_section("c") - Cohort training required
3. add_section("d") - Company equipment provided
4. add_section("e") - Relocation support needed
5. add_section("f") - Normally remote work arrangement
6. submit() - Finalize selection when all required sections are added

## Cautions
- Do not include untested sections like x (Referral award) or y (Anniversary benefit)
- Verify all policy dependencies before final submission
- Ensure no duplicates or missing sections in the draft

Current observations and environment feedback always override this skill.