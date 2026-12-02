# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cross_city_move: true`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `company_equipment: true` → include section `d`).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `access_slot: 2027-03-22 14:00 UTC`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude section `c`).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Sections are included based on attribute values, not user requests unless explicitly stated.
- **multi-select-ol01-r11**: Section `d` (handover) is required when `cross_city_move` is true.
- **multi-select-ol01-r17**: Section `d` is required when `cross_city_move` is true, even if `support_requested` is false.

## Execution Checklist
1. **Section `a` (Position & Start Date)**: Always required. Include `position` and `start_date` from the reference.
2. **Section `b` (Contact Info)**: Always required. Include `contact_name` and `contact_email`.
3. **Section `d` (Handover)**: Required when `cross_city_move` is true. Include `handover_method` and `handover_date`.
4. **Section `f` (Access Slot)**: Required when `normally_remote` is true. Include `access_slot`.
5. **Section `g` (Benefits)**: Required when `company_equipment` is true. Include `benefit_name`.
6. **Section `x` (Referral Code)**: Included in the reference. Include `referral_code`.

## Cautions
- Sections are included only if their attributes are true or fields are explicitly provided in the reference.
- Duplicates of sections invalidate the draft, even if the first copy is correct.
- Relocation sections (e.g., `e`) are not required when `support_requested` is false.
- Benefits sections (e.g., `g`) are included only if `company_equipment` is true.

Current observations and environment feedback always override this skill.