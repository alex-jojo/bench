# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on company equipment provisions and employee attributes.

## Possible Strategies
1. Always include section a (Appointment) as mandatory
2. Add section d (Equipment handover) when company_equipment is true
3. Exclude other sections based on policy conditions

## Retrieved Lessons
- From multi-select-ol01-r12: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol01-r01: Section a (Appointment) is always mandatory
- From multi-select-ol01-r05: Appointment scheduling is mandatory and must occur first

## Execution Checklist
1. Check company_equipment flag (true in current observation)
2. Add section a (Appointment) using add_section("a")
3. Add section d (Equipment handover) using add_section("d")
4. Verify no other sections are required based on policy
5. Submit when all required sections are added

## Cautions
- Do not assume other sections are required without explicit policy justification
- Ensure appointment scheduling is completed before other sections
- Verify equipment handover is only added when company_equipment is true

Current observations and environment feedback always override this skill.