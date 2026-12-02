

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Initialize Draft**: Start with an empty draft.
2. **Evaluate Attributes**: Check the employee's attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`).
3. **Include Required Sections**: Add each section based on the following rules, ensuring no duplicates and correct field values.
4. **Submit**: Call `submit()` only when the draft contains exactly one copy of every required section with all fields correct.

## Conditional Rules

### Always Required Sections
- **Section a (Position and Start Date)**: Required regardless of attributes. Include `position` and `start_date` from the reference.
- **Section b (Contact Information)**: Required regardless of attributes. Include `contact_name` and `contact_email` from the reference.

### Conditional Sections
- **Section c (Training Session)**: Required if `cohort_training` is true. Include `training_session` and `training_date` from the reference.
- **Section d (Handover Method/Date)**: Required if `cross_city_move` is true. Include `handover_method` and `handover_date` from the reference.
- **Section e (Relocation Contact/Deadline)**: Required if `cross_city_move` is true. Include `relocation_contact` and `relocation_deadline` from the reference.
- **Section f (Access Slot)**: Required if `normally_remote` is true. Include `access_slot` from the reference.
- **Section x (Referral Code)**: Include if `support_requested` is true, but this is unresolved and may not be required based on policy.

### Excluded Sections
- **Section c (Training)**: Excluded if `cohort_training` is false.
- **Section e (Relocation)**: Excluded if `cross_city_move` is false.
- **Section f (Access Slot)**: Excluded if `normally_remote` is false.
- **Section x (Referral Code)**: Excluded if `support_requested` is false (unresolved).

## Field Accuracy
- All fields in included sections must match the reference values exactly. Incorrect values invalidate the section, even if the section is included.

## Duplicate Handling
- **No Duplicates Allowed**: Each section must appear exactly once in the draft. Duplicates (even with correct fields) result in task failure.

## Unresolved Cases
- **Company Equipment (true)**: No section is required for `company_equipment` based on the evidence. The reference includes `benefit_name` but it is not tied to a catalog section.
- **Section x (Referral Code)**: Inclusion is uncertain. Some trajectories include it when `support_requested` is true, but the policy does not explicitly mandate it.
- **Section g (Benefits)**: No clear rule exists for its inclusion, though the reference includes `benefit_name`.

## Policy Notes
- **Fixed Policy**: Sections are included based on explicit attributes and reference data. Sections are required according to up to two attributes.
- **Field Validation**: Correct field values are critical. A single incorrect field in a required section results in task failure.

## Example Workflow
1. **Check Attributes**: `cross_city_move = true`, `cohort_training = true`, `normally_remote = true`.
2. **Include Sections**: a, b, c, d, e, f.
3. **Verify Fields**: Ensure all fields match the reference.
4. **Submit**: Only after all sections are correctly included once.

## Conclusion
This skill ensures the onboarding letter includes all required sections based on the employee's attributes, adheres to field accuracy, and avoids duplicates. Unresolved cases are noted for further policy clarification.
```