# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees based on their profile flags and relocation support requirements.

## Possible Strategies
1. Confirm mandatory appointment scheduling (a) using the appointment-scheduling skill
2. Add relocation support (e) when support_requested is true
3. Include onboarding contact (b) for coordination when relocation support is requested
4. Add referral award (x) and anniversary benefit (y) as standard benefits
5. Exclude equipment handover (d) when company_equipment is false

## Retrieved Lessons
- When support_requested is true, relocation support (e) is required
- Mandatory appointment scheduling (a) is always required for onboarding
- Onboarding contact (b) is needed for coordination when relocation support is requested
- Referral award (x) and anniversary benefit (y) are standard benefits for supported employees
- Equipment handover (d) is only required when company_equipment is true

## Execution Checklist
1. Add section a (Appointment) using add_section("a")
2. Add section e (Relocation support) using add_section("e")
3. Add section b (Onboarding contact) using add_section("b")
4. Add section x (Referral award) using add_section("x")
5. Add section y (Anniversary benefit) using add_section("y")
6. Submit the completed selection using submit()

## Cautions
- Do not add equipment handover (d) when company_equipment is false
- Ensure all sections are added exactly once
- Verify relocation support (e) is included when support_requested is true
- Mandatory appointment scheduling (a) must be completed before other sections
- Standard benefits (x, y) should be included for supported employees

Current observations and environment feedback always override this skill.