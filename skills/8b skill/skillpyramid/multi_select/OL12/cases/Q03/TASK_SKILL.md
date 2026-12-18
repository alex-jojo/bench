# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees based on company equipment and other attributes, ensuring compliance with policy guidelines.

## Possible Strategies
1. Add mandatory Appointment (a) section
2. Add Equipment handover (d) when company_equipment is true
3. Exclude other sections based on attribute values

## Retrieved Lessons
- Always include Appointment (a) as a mandatory section
- Add Equipment handover (d) when company_equipment is true
- Exclude Relocation support (e), Remote access (f), and other conditional sections when their respective flags are false

## Execution Checklist
1. Add section 'a' (Appointment) using add_section("a")
2. Add section 'd' (Equipment handover) using add_section("d")
3. Submit the draft with add_section("a") and add_section("d")

## Cautions
- Do not add sections based on flag names alone; verify policy requirements
- Ensure no duplicate sections are added
- Submit only when all required sections are included

Current observations and environment feedback always override this skill.