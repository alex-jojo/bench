# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify and include the required onboarding letter sections based on the employee's attributes and work order flags.

## Possible Strategies
1. Evaluate each catalog section's attribute dependencies.
2. Map work order flags to section requirements.
3. Validate section inclusion against reference data.

## Retrieved Lessons
- **multi-select-ol08-r02**: Attribute-based section inclusion logic (cross_city_move and support_requested together require section `e`).
- **multi-select-ol08-r04**: Section validation requirements (section `d` is required when `support_requested` is true).
- **multi-select-ol08-r18**: Work order flag mapping (section `d` required when `company_equipment` is true).

## Execution Checklist
1. **Section `a` (Position/Start Date)**: Always required. Include `position` and `start_date` from reference data.
2. **Section `b` (Contact Info)**: Always required. Include `contact_name` and `contact_email` from reference data.
3. **Section `d` (Handover)**: Required when `support_requested` is true. Include `handover_method` and `handover_date` from reference data.
4. **Section `f` (Access Slot)**: Required when `normally_remote` is true. Include `access_slot` from reference data.
5. **Section `x` (Referral Code)**: Required when `support_requested` is true. Include `referral_code` from reference data.

## Cautions
- Ensure attribute dependencies are evaluated against the current work order's specific flag values, not generic conditions.
- Verify that all required sections have correct field values from the reference data.
- Do not include sections not explicitly required by attributes or reference data.