# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy, ensuring compliance with conditional requirements.

## Possible Strategies
1. Use `appointment-remote-access` for mandatory sections "a" (Appointment) and "f" (Remote access)
2. Add "d" (Equipment handover) when `company_equipment = true`
3. Exclude other sections based on policy rules

## Retrieved Lessons
- **appointment-remote-access**: Requires "a" when `cross_city_move = true`, "f" when `normally_remote = true`
- **multi-select-ol02-r05**: Requires "d" when `company_equipment = true`
- **multi-select-ol02-r15**: Confirms "a" and "f" requirements for cross-city or remote employees

## Execution Checklist
1. [add_section("a")] - Required when cross_city_move = true
2. [add_section("f")] - Required when normally_remote = true
3. [add_section("d")] - Required when company_equipment = true
4. [submit()] - Finalize selection when all required sections are added

## Cautions
- Do not assume section names indicate requirements
- Verify policy dependencies explicitly
- Ensure no duplicate sections are added
- Only add sections explicitly required by policy

Current observations and environment feedback always override this skill.