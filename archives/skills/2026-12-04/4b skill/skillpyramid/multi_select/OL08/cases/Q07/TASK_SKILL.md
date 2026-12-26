# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, then generate the letter with correct field values.

## Possible Strategies
1. Evaluate each section's required attributes against the employee's profile.
2. Generate sections with correct field values from the reference data.
3. Submit the completed draft once all required sections are included with correct fields.

## Retrieved Lessons
- **Cross-City Move (true):** Relocation section (e) is required regardless of support_requested.
- **Always Required Sections:** Position (a), contact info (b).
- **Validation Rules:** Section fields must match reference data exactly.

## Execution Checklist
- Check if cross_city_move is true → include section e.
- Check if support_requested is true → include section d (if applicable).
- Check if normally_remote is true → include section f (if applicable).
- Ensure all required sections (a, b, e) have correct fields from the reference.
- Submit the draft only after all required sections are correctly included.

## Cautions
- Attribute-based inclusion overrides reference data values.
- Verify field consistency between sections and reference.
- Missing or incorrect fields in any section will result in task failure.
- Always submit the draft once all required sections are correctly included.