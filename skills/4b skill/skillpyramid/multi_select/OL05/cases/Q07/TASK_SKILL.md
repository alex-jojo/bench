# Onboarding Letter Generation Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on the employee's attributes, particularly cross-city move status, and populate them with correct field values from the work order reference.

## Possible Strategies
1. Identify required sections based on the employee's attributes (cross_city_move, support_requested, normally_remote, etc.).
2. Populate each required section with the correct field values from the work order reference.
3. Submit the completed letter once all required sections are correctly included.

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a) and contact info (section b) are always included.
- **Cross-city move (true)**: Handover method/date (section d) is included.
- **Support requested (false)**: Relocation contact/deadline (section e) is excluded.
- **Normally remote (false)**: Access slot (section f) is excluded.
- **Cohort training (false)**: Training session (section c) is excluded.
- **Company equipment (false)**: Equipment details (section g) are excluded.

## Execution Checklist
1. **Check attributes**: 
   - `cross_city_move` is true → include section d (handover method/date).
   - `support_requested` is false → exclude section e (relocation contact/deadline).
   - `normally_remote` is false → exclude section f (access slot).
   - `cohort_training` and `company_equipment` are false → exclude sections c and g.
2. **Populate sections**:
   - Section a: Use `position` and `start_date` from the reference.
   - Section b: Use `contact_name` and `contact_email` from the reference.
   - Section d: Use `handover_method` and `handover_date` from the reference.
3. **Submit** the letter once all required sections are correctly included.

## Cautions
- Only include sections explicitly required by the attributes.
- Ensure all fields in included sections match the reference data.
- Avoid adding unnecessary sections or incorrect field values.
- Cross-city move status directly influences the inclusion of handover-related sections.

Current observations and environment feedback always override this skill.