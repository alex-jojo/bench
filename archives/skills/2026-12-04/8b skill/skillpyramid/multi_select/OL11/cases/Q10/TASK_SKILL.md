# Onboarding Letter Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including the correct sections based on employee attributes and populate them with the appropriate fields from the work order reference.

## Possible Strategies
1. Evaluate the employee's attributes to determine required sections.
2. Write each required section with the correct field values from the reference data.
3. Submit the completed draft once all required sections are included.

## Retrieved Lessons
- **Section A (Position & Start Date):** Always required.
- **Section B (Contact Info):** Always required.
- **Section C (Training Details):** Required if `cohort_training` is true.
- **Section D (Handover Method/Date):** Required if both `cross_city_move` and `support_requested` are true.
- **Section E (Relocation Details):** Required if both `cross_city_move` and `support_requested` are true.
- **Section F (Access Slot):** Required if `normally_remote` is false.

## Execution Checklist
- **Check Attributes:** Verify `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`.
- **Write Section A:** Include position and start date from the reference.
- **Write Section B:** Include contact name and email from the reference.
- **Write Section C:** Include training session and date if `cohort_training` is true.
- **Write Section D:** Include handover method and date if both `cross_city_move` and `support_requested` are true.
- **Write Section E:** Include relocation contact and deadline if both `cross_city_move` and `support_requested` are true.
- **Write Section F:** Include access slot if `normally_remote` is false.
- **Submit Draft:** Call submit() after all required sections are written.

## Cautions
- Ensure all field values match the reference data exactly.
- Avoid duplicate sections by strictly following attribute-to-section mapping.
- Reserve the final submit() call until all required sections are validated.

Current observations and environment feedback always override this skill.