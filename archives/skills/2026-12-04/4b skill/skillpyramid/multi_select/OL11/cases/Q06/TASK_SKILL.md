# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values from the reference data.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the employee's attributes (normally_remote, cohort_training, company_equipment, cross_city_move, support_requested)
2. Check work order flags for inclusion criteria
3. Map reference data to required sections

## Retrieved Lessons
- **multi-select-ol11-r14**: Section inclusion rules based on flags (e.g., `normally_remote` determines access slot inclusion)
- **multi-select-ol11-r18**: Work order flag analysis (e.g., `support_requested` triggers handover details)
- **multi-select-ol11-r03**: Attribute-based inclusion logic (e.g., `cross_city_move` triggers relocation section)

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` from reference.
2. **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` from reference.
3. **Section c (Training)**: Not required when `cohort_training` is false.
4. **Section d (Handover)**: Not required when `support_requested` is false and `company_equipment` is false.
5. **Section e (Relocation)**: Not required when `cross_city_move` is false.
6. **Section f (Access Slot)**: Not required when `normally_remote` is true.
7. **Section g (Benefit)**: Not required when no attribute explicitly triggers it.

## Cautions
- Ensure field values align with reference data.
- Avoid duplicate sections.
- Verify attribute-flag consistency.
- Current observations and environment feedback always override this skill.