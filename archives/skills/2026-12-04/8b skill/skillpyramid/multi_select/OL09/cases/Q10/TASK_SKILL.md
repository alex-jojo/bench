# Onboarding Letter Creation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Include conditional sections based on attribute combinations
3. Validate section inclusion against policy constraints
4. Submit the completed letter with all required sections

## Retrieved Lessons
- Use always-required-sections-a-b for foundational information
- Include section C (Training) when cohort_training is true
- Include section E (Relocation Support) when both cross_city_move and support_requested are true
- Avoid including sections for false attributes
- Ensure all fields match reference data exactly

## Execution Checklist
1. Reuse sections a and b with position/start date and contact info
2. Check if cohort_training is true → write section C with training details
3. Check if cross_city_move and support_requested are both true → write section E with relocation details
4. Verify no duplicate sections are added
5. Confirm all fields match reference data
6. Call submit() when all required sections are correctly included

## Cautions
- Do not include sections for false attributes
- Ensure section E only appears when both cross_city_move and support_requested are true
- Verify all field values match the reference data exactly
- Avoid duplicate sections in the draft
- Reserve one call for submit() after all sections are written

Current observations and environment feedback always override this skill.