# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee profile facts and company policy.

## Possible Strategies
1. Check the five key facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
2. Apply company policy to determine which sections are required.
3. Use the catalog to map facts to section IDs.

## Retrieved Lessons
- If cohort_training is true, "Training schedule" (c) is required.
- If company_equipment is true, "Equipment handover" (d) is required.
- "Onboarding contact" (b) is always required.
- "Relocation support" (e) is required if cross_city_move is true or support_requested is true.

## Execution Checklist
- Check if cohort_training is true → add "Training schedule" (c)
- Check if company_equipment is true → add "Equipment handover" (d)
- Check if cross_city_move is true or support_requested is true → add "Relocation support" (e)
- Always add "Onboarding contact" (b)

## Cautions
- Do not assume section requirements based on option names alone.
- Verify that all selected sections match the current employee profile.
- Ensure no duplicate sections are added.