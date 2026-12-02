# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against catalog section requirements.
2. Check work order flags for mandatory sections (e.g., company_equipment → section d).
3. Validate section fields against reference data to ensure accuracy.

## Retrieved Lessons
- **multi-select-ol08-r06**: Attribute-based section inclusion (company_equipment true → section d).
- **multi-select-ol08-r18**: Work order flag analysis (always required sections a and b).
- **multi-select-ol08-r04**: Section validation rules (section d requires handover_method and handover_date).

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Use "Office Coordinator" and "2027-01-25".
2. **Section b (Contact Info)**: Always required. Use "Robin Hale" and "robin.hale@example.org".
3. **Section d (Handover)**: Required when `company_equipment` is true. Use "courier delivery" and "2027-01-22".
4. **Section e (Relocation)**: Excluded due to `support_requested` false and `cross_city_move` false.
5. **Section f (Access Slot)**: Excluded due to `normally_remote` false.
6. **Section g (Benefit Name)**: Not required based on current flags.

## Cautions
- Incorrect section inclusion or field values will result in letter failure.
- Always verify fields against reference data.
- Missing required sections (e.g., d) or incorrect values (e.g., access_slot) will fail the task.
- Section order is unrestricted, but all required sections must be included once with correct fields.