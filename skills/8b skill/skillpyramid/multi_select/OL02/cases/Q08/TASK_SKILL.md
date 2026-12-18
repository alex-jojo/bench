# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with relocation support requests by evaluating policy constraints and fact dependencies.

## Possible Strategies
1. Check if relocation support is requested (`support_requested = true`)
2. Verify if company equipment is not issued (`company_equipment = false`)
3. Add "e" (Relocation support) when both conditions are met
4. Exclude other sections not directly tied to explicit facts

## Retrieved Lessons
- When `support_requested = true` and `company_equipment = false`, "e" (Relocation support) is required
- Sections "a" (Appointment) and "f" (Remote access) depend on `cross_city_move` or `normally_remote`, which are false here
- "b" (Onboarding contact), "c" (Training schedule), "d" (Equipment handover), "x" (Referral award), and "y" (Anniversary benefit) are not triggered by the current facts

## Execution Checklist
- Check `support_requested` and `company_equipment` values
- Add "e" if both conditions are met
- Submit when all required sections are added

## Cautions
- Policy may require sections not directly tied to explicit facts
- Verify each catalog entry independently
- Do not assume section requirements based on names alone

Current observations and environment feedback always override this skill.