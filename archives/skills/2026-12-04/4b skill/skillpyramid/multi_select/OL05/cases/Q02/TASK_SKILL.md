# Onboarding Letter Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes and work order data.

## Possible Strategies
1. Identify required sections using the policy and employee attributes.
2. Use the reference data to populate fields for each section.
3. Ensure all required sections are included and no duplicates exist.

## Retrieved Lessons
- onboarding-letter-section-inclusion-policy: Maps attributes to section requirements.
- multi-select-ol05-r03: Defines inclusion rules for employee attributes.
- multi-select-ol05-r15: Establishes rules for required sections based on attributes.

## Execution Checklist
1. Check if `cohort_training` is true → include section c (training session).
2. Always include section a (position/start_date) and section b (contact info).
3. Verify `cross_city_move` is false → exclude sections d and e.
4. Check `normally_remote` is false → exclude section f.
5. Confirm `company_equipment` is false → exclude section g.
6. Use reference data to populate fields for included sections.
7. Call `write_section` for each required section with correct fields.
8. Submit the draft after ensuring all required sections are included with correct fields.

## Cautions
- Ensure sections are only included if they match at least two relevant attributes.
- Avoid including sections that don't apply to the employee's situation.
- Check for duplicates and correct field values in included sections.
- Current observations and environment feedback always override this skill.