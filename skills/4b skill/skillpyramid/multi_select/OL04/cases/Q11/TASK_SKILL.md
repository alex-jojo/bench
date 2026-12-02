# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) and reference data, ensuring each section is included exactly once with correct fields.

## Possible Strategies
1. Evaluate employee attributes against catalog inclusion rules.
2. Include sections explicitly required by attributes (e.g., training for cohort_training = true, relocation for support_requested = true).
3. Exclude sections not mandated by attributes or reference data.
4. Ensure each required section is included exactly once with correct field values from the work order.
5. Validate that all included sections align with the reference catalog and policy constraints.

## Retrieved Lessons
- **multi-select-ol04-r14**: Sections are required based on attribute values. If `company_equipment` is true, section `d` (handover method) is required. If `normally_remote` is true, section `f` (access slot) is required.
- **multi-select-ol04-r20**: Sections are required based on flag values. If `cross_city_move` is true and `support_requested` is true, section `e` (relocation) is required. If `normally_remote` is true, section `f` (access slot) is required.
- **multi-select-ol04-r10**: Sections are required based on attribute values. If `support_requested` is true, section `e` (relocation) is required. If `cohort_training` is true, section `c` (training) is required.

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Use `position` and `start_date` from reference data.
2. **Section b (Contact Info)**: Always required. Use `contact_name` and `contact_email` from reference data.
3. **Section d (Handover Method/Date)**: Required if `company_equipment` is true. Use `handover_method` and `handover_date` from reference data.
4. **Section f (Access Slot)**: Required if `normally_remote` is true. Use `access_slot` from reference data.

## Cautions
- Ensure no sections are omitted or added unnecessarily. Verify field values match reference data exactly.
- Avoid duplicate sections. Only include sections explicitly required by attributes or reference data.
- If `support_requested` is false, exclude section `e` (relocation) even if `cross_city_move` is true.
- If `cohort_training` is false, exclude section `c` (training) even if `cross_city_move` is true.