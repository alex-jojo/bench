# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values are used.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data fields.
2. Use the catalog policy to decide which sections are required.
3. Map reference data fields to section requirements.
4. Execute write_section calls for required sections.
5. Submit completed draft.

## Retrieved Lessons
- **multi-select-ol12-r15**: Section inclusion rules based on attributes (cohort_training, support_requested, normally_remote).
- **multi-select-ol12-r20**: Current letter requirements for remote/onboarding (normally_remote, cross_city_move).
- **multi-select-ol12-r01**: Work order flag-based section inclusion (support_requested, cross_city_move).

## Execution Checklist
1. **Section a (Position/Start Date)**: Required when `cohort_training` is true. Include fields: position="Design Assistant", start_date="2027-02-08".
2. **Section b (Contact Details)**: Always required. Include fields: contact_name="Casey Moss", contact_email="casey.moss@example.org".
3. **Section c (Training)**: Required when `cohort_training` is true. Include fields: training_session="TR-4803", training_date="2027-02-09".
4. **Section d (Handover)**: Excluded because `cross_city_move` is false.
5. **Section e (Relocation)**: Excluded because `support_requested` is false.
6. **Section f (Access Slot)**: Excluded because `normally_remote` is true.

## Cautions
- Attribute overrides may require section inclusion even with conflicting reference data fields.
- Ensure field values match the reference data exactly to avoid submission errors.
- Only include sections explicitly required by the policy and attributes.
- Verify that all required sections are included with correct fields before submitting.