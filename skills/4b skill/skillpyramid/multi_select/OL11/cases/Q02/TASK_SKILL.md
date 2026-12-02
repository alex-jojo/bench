# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are added with correct field values.

## Possible Strategies
1. **Cohort Training**: If `cohort_training` is true, include the training section (`c`) with `training_session` and `training_date`.
2. **Relocation Details**: If `cross_city_move` is true or `support_requested` is true, include the relocation section (`e`) with `relocation_contact` and `relocation_deadline`.
3. **Access Slot**: If `normally_remote` is false, include the access slot section (`f`) with `access_slot`.
4. **Contact Information**: Always include sections `a` (position/start date) and `b` (contact name/email).

## Retrieved Lessons
- **multi-select-ol11-r03**: Use `cohort_training` to include training sections.
- **multi-select-ol11-r05**: Use `cross_city_move` and `support_requested` to determine relocation sections.
- **multi-select-ol11-r09**: Always include contact information.
- **multi-select-ol11-r13**: Use `normally_remote` to determine access slot inclusion.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Use `position` and `start_date` from the reference.
2. **Section b (Contact Info)**: Always required. Use `contact_name` and `contact_email` from the reference.
3. **Section c (Training)**: Include if `cohort_training` is true. Use `training_session` and `training_date` from the reference.
4. **Section f (Access Slot)**: Include if `normally_remote` is false. Use `access_slot` from the reference.

## Cautions
- Ensure section inclusion is based on exact attribute matches, not assumptions.
- Verify reference data fields before inclusion.
- Avoid duplicate sections; only include each section once.
- If `cross_city_move` is false and `support_requested` is false, exclude section `e`.
- If `company_equipment` is false, no equipment-related section is required.