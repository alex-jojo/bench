# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cohort_training, cross_city_move, support_requested) and reference data, ensuring each section is included exactly once with correct fields.

## Possible Strategies
1. Evaluate employee attributes against catalog inclusion rules.
2. Include sections explicitly required by attributes (e.g., training for cohort_training = true, relocation for support_requested = true).
3. Exclude sections not mandated by attributes or reference data.
4. Ensure each required section is included exactly once with correct field values from the work order.
5. Validate that all included sections align with the reference catalog and policy constraints.

## Retrieved Lessons
- **multi-select-ol04-r08**: Sections `a` (Position & Start Date), `b` (Contact Info), `c` (Training), and `e` (Relocation) are required based on attributes.
- **multi-select-ol04-r10**: Section `e` (Relocation) is required when `support_requested` is true, even if `cross_city_move` is true.
- **multi-select-ol04-r17**: Section `c` (Training) is required when `cohort_training` is true, and section `b` (Contact Info) is always required.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Use `position` and `start_date` from the work order.
2. **Section b (Contact Info)**: Always required. Use `contact_name` and `contact_email` from the work order.
3. **Section c (Training)**: Required when `cohort_training` is true. Use `training_session` and `training_date` from the work order.
4. **Section e (Relocation)**: Required when `support_requested` is true. Use `relocation_contact` and `relocation_deadline` from the work order.

## Cautions
- Ensure attribute values are correctly mapped to section requirements.
- Verify reference data fields match section field names.
- Avoid duplicate sections.
- Section `d` (Handover Method/Date) is not required here despite `cross_city_move` being true, as `support_requested` is true and relocation details are prioritized.
- Section `f` (Access Slot) is not required here as `normally_remote` is false.