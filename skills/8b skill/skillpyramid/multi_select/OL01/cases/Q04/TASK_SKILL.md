# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete onboarding letter with required sections based on employee attributes, using conditional logic to determine section inclusion and field values.

## Possible Strategies
1. Identify mandatory sections (a/b) via reusable skill for position/start date and contact details
2. Add conditional sections based on attribute values:
   - Section "c" (Training) if cohort_training is true
   - Section "d" (Handover) if company_equipment is true
3. Verify all sections have correct field values from reference data
4. Submit the completed letter when all required sections are properly included

## Retrieved Lessons
- Use mandatory sections "a" and "b" for position/start date and contact details
- Include Section "c" (Training Session & Date) when cohort_training is true
- Include Section "d" (Handover Method & Date) when company_equipment is true
- Ensure no duplicate sections are added
- Fields must match reference data exactly

## Execution Checklist
1. Confirm mandatory sections "a" and "b" are included via reuse
2. Check if cohort_training is true → write_section("c", {training_session: "TR-7317", training_date: "2027-02-04"})
3. Check if company_equipment is true → write_section("d", {handover_method: "desk pickup", handover_date: "2027-01-29"})
4. Verify all sections have correct field values from reference data
5. Call submit() when all required sections are correctly included

## Cautions
- Do not add sections for cross_city_move or support_requested as they are false
- Ensure no duplicate sections are written
- Fields must match reference data exactly
- Reserve at least one call for final submission
- If any section has incorrect fields, the draft becomes invalid

Current observations and environment feedback always override this skill.