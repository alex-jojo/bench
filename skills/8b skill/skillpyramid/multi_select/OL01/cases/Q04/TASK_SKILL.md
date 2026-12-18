# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy dependencies.

## Possible Strategies
1. Always include section a (Appointment) and b (Onboarding contact) as mandatory
2. Add section d (Equipment handover) when company_equipment is true
3. Exclude sections e (Relocation support) and x (Referral award) when support_requested is false and cross_city_move is false
4. Avoid adding sections c (Training schedule) and f (Remote access) when their conditional triggers are not met

## Retrieved Lessons
- From multi-select-ol01-r01: Always include a (Appointment) and b (Onboarding contact)
- From multi-select-ol01-r06: Include d (Equipment handover) when company_equipment is true
- From multi-select-ol01-r11: Exclude e (Relocation support) when support_requested is false

## Execution Checklist
1. Add section a (Appointment) - Mandatory
2. Add section b (Onboarding contact) - Mandatory
3. Add section d (Equipment handover) - company_equipment is true
4. Verify no other sections are required based on current facts

## Cautions
- Do not assume requirements based on fact names
- Verify each catalog entry independently
- Avoid adding sections c (Training schedule) or f (Remote access) without meeting their specific conditions
- Ensure no duplicate section IDs in the draft

Current observations and environment feedback always override this skill.