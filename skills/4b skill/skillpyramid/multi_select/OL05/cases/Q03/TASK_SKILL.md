# Onboarding Letter Section Inclusion Policy Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections of an onboarding letter are required based on employee attributes and work order data.

## Possible Strategies
1. Evaluate the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to identify required sections.
2. Include sections based on the following rules:
   - **Always required**: Section a (Position & Start Date), Section b (Contact Info).
   - **Conditional on attributes**:
     - `cross_city_move` → Section d (Handover Method & Date).
     - `support_requested` → Section e (Relocation Contact & Deadline).
     - `normally_remote` → Section f (Access Slot).
     - `company_equipment` → Section g (Equipment Details).
   - **Excluded if attributes are false**: Sections related to attributes not met (e.g., no cross-city move → no relocation sections).

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a), contact info (section b) are always included.
- **Conditional inclusion**: Sections are added only when their corresponding attributes are true.
- **Reference data**: Values from the reference are used for included sections.

## Execution Checklist
1. **Check attributes**:
   - `cohort_training`: false → Section c (Training Session) is excluded.
   - `company_equipment`: true → Section g (Equipment Details) is excluded (reference data does not include it).
   - `cross_city_move`: false → Section d (Handover Method & Date) is excluded.
   - `support_requested`: false → Section e (Relocation Contact & Deadline) is excluded.
   - `normally_remote`: false → Section f (Access Slot) is excluded.
2. **Write required sections**:
   - Section a: Position = "Office Coordinator", Start Date = "2027-01-25".
   - Section b: Contact Name = "Robin Hale", Contact Email = "robin.hale@example.org".
3. **Submit** the letter once all required sections are correctly added.

## Cautions
- Ensure fields are correctly mapped from work order data.
- Verify section inclusion based on policy rules, not just work order fields.
- If a section is excluded due to an attribute being false, do not include it.
- The reference data includes values for all sections, but inclusion is determined by the attributes.