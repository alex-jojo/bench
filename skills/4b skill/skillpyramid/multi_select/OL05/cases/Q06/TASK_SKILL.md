# Onboarding Letter Section Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including only the required sections based on the employee's attributes (normally_remote, cohort_training, cross_city_move, support_requested, company_equipment) and reference data.

## Possible Strategies
1. Evaluate the employee's attributes to determine which sections are required.
2. Include sections a (position/start_date), b (contact info), and f (access_slot) based on the current attributes.
3. Verify that all required sections have correct field values from the reference data.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Always include sections a and b. Include section f when normally_remote is true.
- **multi-select-ol05-r18**: Sections a, b, d, f are required. However, cross_city_move is false, so section d is excluded.
- **multi-select-ol05-r11**: Section f is required when normally_remote is true. Sections e and g are excluded based on attributes.

## Execution Checklist
1. Check if normally_remote is true → include section f (access_slot).
2. Always include sections a (position/start_date) and b (contact info).
3. Verify cross_city_move is false → exclude section d.
4. Verify support_requested is false → exclude section e.
5. Verify cohort_training is false → exclude section c.
6. Verify company_equipment is false → exclude section g.
7. Ensure all included sections have correct field values from the reference data.
8. Call submit after all required sections are included.

## Cautions
- Only include sections required by the attributes. Do not add unneeded sections.
- Verify that all fields in included sections match the reference data exactly.
- The policy may have unresolved cases, but follow the fixed rules strictly.
- If a section is excluded due to an attribute being false, do not include it even if the reference data contains it.