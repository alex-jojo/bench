# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring sections are included only when mandated by policy or explicit attributes.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work order flags.
2. Include sections based on:
   - Always-required sections (position/start date, contact info)
   - Attribute-specific sections (training, relocation, handover)
   - Conditional inclusion based on up to two attributes
3. Validate that each section is included exactly once with correct field values.
4. Exclude sections not required by attributes or policy.

## Retrieved Lessons
- **attribute-based-onboarding-section-inclusion-policy**: Guides inclusion based on attributes and policy.
- **multi-select-ol09-r01**: Cross-city move (false) and normally remote (false) do not require relocation or access slot sections.
- **multi-select-ol09-r17**: Support requested (false) excludes relocation and handover sections.
- **multi-select-ol09-r18**: Cohort training (true) requires training session section.
- **multi-select-ol09-r19**: Position and contact info are always required.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` from reference.
2. **Section b (Contact Details)**: Always required. Include `contact_name` and `contact_email` from reference.
3. **Section c (Training Session)**: Required when `cohort_training` is true. Include `training_session` and `training_date` from reference.
4. **Section d (Handover Details)**: Required when `support_requested` is true. Exclude if `support_requested` is false.
5. **Section e (Relocation Details)**: Required when `cross_city_move` is true. Exclude if `cross_city_move` is false.
6. **Section f (Access Slot)**: Required when `normally_remote` is true. Exclude if `normally_remote` is false.
7. **Section g (Benefits)**: Not required unless explicitly mandated by policy.

## Cautions
- Policy rules may vary between work orders; always verify field values against reference data.
- Sections are only included when explicitly required by attributes or policy.
- Field values must match reference data exactly.
- Unresolved ambiguities (e.g., company equipment, benefits) may require further policy clarification.

Current observations and environment feedback always override this skill.