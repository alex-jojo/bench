# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order flags and employee attributes, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. **Analyze Work Order Flags**: Evaluate `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote` to map to required sections.
2. **Map Flags to Sections**: Use the policy and reference data to determine which sections are required.
3. **Verify Reference Data Alignment**: Ensure fields in the draft match the reference data exactly.
4. **Generate write_section Calls**: Append the correct sections with their fields from the reference data.

## Retrieved Lessons
- **multi-select-ol06-r16**: Sections are included based on flags (e.g., `cross_city_move` → section `d`, `normally_remote` → section `f`).
- **multi-select-ol06-r01**: `support_requested` → section `e`, `cohort_training` → section `c`.
- **multi-select-ol06-r17**: Always-required sections `a` (position/start date) and `b` (contact info).

## Execution Checklist
- **Section a (Position & Start Date)**: Always required. Include `position` and `start_date` from reference data.
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` from reference data.
- **Section d (Handover)**: Required when `cross_city_move` is true. Include `handover_method` and `handover_date` from reference data.
- **Section f (Access Slot)**: Required when `normally_remote` is false. Include `access_slot` from reference data.
- **Section x (Referral Code)**: Required when `referral_code` is present in reference data. Include `referral_code` from reference data.
- **Section c (Training)**: Required when `cohort_training` is true. Include `training_session` and `training_date` from reference data.
- **Section e (Relocation)**: Required when `support_requested` is true. Include `relocation_contact` and `relocation_deadline` from reference data.

## Cautions
- Ensure field values strictly match reference data.
- Avoid duplicate sections.
- Verify flag-to-section mapping accuracy.
- If `support_requested` is false, exclude section `e`.
- If `company_equipment` is true, exclude section `g` (benefit name) unless explicitly required.