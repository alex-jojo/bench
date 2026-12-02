# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes while reusing foundational sections for all cases.

## Possible Strategies
1. Include mandatory sections a and b (Position & Start Date, Contact Name & Email) via reuse
2. Add conditional sections based on attribute flags:
   - Section C (Training) if cohort_training is true
   - Section E (Equipment) if company_equipment is true
3. Verify all sections have correct field values from reference data
4. Submit the completed letter when all required sections are included

## Retrieved Lessons
- Use foundational sections a and b as always required
- Include section C when cohort_training is true
- Include section E when company_equipment is true
- Ensure no section appears more than once
- Field values must match reference data exactly

## Execution Checklist
1. Confirm mandatory sections a and b are included via reuse with correct data
2. Check if cohort_training is true → write section C with training details
3. Check if company_equipment is true → write section E with equipment details
4. Validate all sections have correct field values from reference data
5. Call submit() when all required sections are correctly included

## Cautions
- Do not include sections unless their conditions are met
- Ensure no duplicate sections in the draft
- Field values must match reference data exactly
- Reserve submit() for the final step after all sections are verified

Current observations and environment feedback always override this skill.