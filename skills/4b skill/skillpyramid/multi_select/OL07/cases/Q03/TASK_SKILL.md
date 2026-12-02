# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. **Always Required Sections**: Include sections a (position/start date) and b (contact info) regardless of flags.
2. **Conditional Inclusion**: Include sections based on specific flags (e.g., `support_requested`, `company_equipment`, `normally_remote`).
3. **Policy Compliance**: Follow the fixed policy for section inclusion, excluding sections not mandated by the flags or reference data.

## Retrieved Lessons
- **Always Required Sections**: Sections a and b are always included, as evidenced by their presence in the final draft.
- **Conditional Inclusion**: Sections are included based on flags (e.g., `support_requested` for section e, `company_equipment` for section d).
- **Policy Compliance**: Sections are excluded when their inclusion criteria are not met (e.g., `cohort_training` false excludes section c).

## Execution Checklist
1. **Section a (Position & Start Date)**:
   - Include always required fields: `position` and `start_date`.
   - Use reference values: "Office Coordinator", "2027-01-25".

2. **Section b (Contact Info)**:
   - Include always required fields: `contact_name` and `contact_email`.
   - Use reference values: "Robin Hale", "robin.hale@example.org".

3. **Section c (Training)**:
   - Exclude if `cohort_training` is false. Not included in this case.

4. **Section d (Handover)**:
   - Include if `company_equipment` is true and `cross_city_move` is false. Excluded here due to `cross_city_move` being false.

5. **Section e (Relocation)**:
   - Include if `support_requested` is true. Excluded here as `support_requested` is false.

6. **Section f (Access Slot)**:
   - Include if `normally_remote` is true. Excluded here as `normally_remote` is false.

## Cautions
- Ensure sections are only added if their inclusion criteria are met.
- Verify field values match reference data to avoid errors.
- Do not include sections not mandated by the flags or policy.