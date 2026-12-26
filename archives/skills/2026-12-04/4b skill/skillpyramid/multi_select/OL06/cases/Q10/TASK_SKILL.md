# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on work order flags and employee attributes, ensuring all required sections are included with correct field values.

## Possible Strategies
1. Evaluate each section's requirements against the work order flags and employee attributes.
2. Use the provided reference data to populate fields for included sections.
3. Exclude sections not required by the policy or attribute combinations.

## Retrieved Lessons
- **multi-select-ol06-r01**: Sections a, b, d, e, f are required based on `cross_city_move`, `support_requested`, and `normally_remote` flags.
- **multi-select-ol06-r07**: Sections a, b, d, e are always required, while section f is included when `normally_remote` is true.
- **multi-select-ol06-r16**: Section e is included when `cross_city_move` is true, and section f is included when `normally_remote` is false.

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Include fields: `position` and `start_date`.
2. **Section b (Contact Details)**: Always required. Include fields: `contact_name` and `contact_email`.
3. **Section d (Handover)**: Required when `cross_city_move` is true. Include fields: `handover_method` and `handover_date`.
4. **Section e (Relocation)**: Required when `support_requested` is true. Include fields: `relocation_contact` and `relocation_deadline`.
5. **Section f (Access Slot)**: Required when `normally_remote` is false. Include field: `access_slot`.
6. **Section x (Referral Code)**: Required when `referral_code` is present in the reference data. Include field: `referral_code`.

**Excluded Sections**:
- **Section c (Training)**: Excluded despite `cohort_training` being true because `support_requested` is true.
- **Section g (Benefit Name)**: Excluded as it is not required by the policy in this case.

## Cautions
- Ensure field values strictly match the work order data.
- Avoid duplicate sections.
- Verify that cross-city move requirements align with support requested.
- Do not include sections not required by the policy or attribute combinations.