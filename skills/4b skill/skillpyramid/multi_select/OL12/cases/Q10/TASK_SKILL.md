# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and catalog policies.

## Possible Strategies
1. Check each catalog entry against the five facts
2. Apply company policy that sections may depend on one or two facts
3. Use retrieved skills as guidance when relevant

## Retrieved Lessons
- Sections a (Appointment), c (Training schedule), and e (Relocation support) are required when cohort training and relocation support are requested
- Onboarding contact (b) is often needed for cross-city moves
- Equipment handover (d) and remote access (f) are rarely required for onboarding

## Execution Checklist
- Check if cohort_training is true → add c (Training schedule)
- Check if cross_city_move is true → add b (Onboarding contact)
- Check if support_requested is true → add e (Relocation support)
- Check if appointment is needed for onboarding process → add a (Appointment)
- Check if equipment is issued → add d (Equipment handover) if company_equipment is true (currently false, so skip)
- Check if remote access is needed → add f (Remote access) if normally_remote is true (currently false, so skip)

## Cautions
- Do not assume section requirements based on names alone
- Verify each section's applicability against the policy
- Ensure no duplicate or missing sections
- Submit only when all required sections are added

Current observations and environment feedback always override this skill.