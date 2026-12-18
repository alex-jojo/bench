# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by the company's policy based on the employee's attributes

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section e (Relocation support) when support_requested is true
3. Add section f (Remote access) only if normally_remote is true
4. Exclude sections c (Training schedule) and d (Equipment handover) when their conditions are false
5. Never include sections x (Referral award) or y (Anniversary benefit)

## Retrieved Lessons
- Always include a (Appointment) and b (Onboarding contact)
- Add e (Relocation support) when support_requested = true
- Exclude c (Training schedule) when cohort_training = false
- Exclude d (Equipment handover) when company_equipment = false
- Never include x (Referral award) or y (Anniversary benefit)

## Execution Checklist
- Check if support_requested is true → Add e
- Verify normally_remote status → Skip f
- Confirm cohort_training is false → Skip c
- Confirm company_equipment is false → Skip d
- Always include a and b

## Cautions
- Do not add sections without direct policy justification
- Verify each section's conditions independently
- Maintain exact section IDs from the catalog
- Never include x (Referral award) or y (Anniversary benefit)

Current observations and environment feedback always override this skill.