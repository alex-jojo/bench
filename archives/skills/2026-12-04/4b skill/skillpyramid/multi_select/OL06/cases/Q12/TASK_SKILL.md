# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, and populate them with correct fields from the reference data.

## Possible Strategies
1. Evaluate each catalog section against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. Include sections that match at least one relevant attribute.
3. Map fields from reference data to required sections.
4. Call `write_section` for each required section.
5. Submit final draft once all required sections are correctly included.

## Retrieved Lessons
- **multi-select-ol06-r18**: Sections a, b, d, e are included when `support_requested` and `cross_city_move` are true.
- **multi-select-ol06-r14**: Section e is included when `support_requested` is true, and section f is included when `normally_remote` is true.
- **multi-select-ol06-r12**: Sections a, b, d, e, f are required based on attributes, with section x (referral code) included if present in reference data.

## Execution Checklist
- **Section a (Position/Start Date)**: Always required. Fields: `position` and `start_date`.
- **Section b (Contact Details)**: Always required. Fields: `contact_name` and `contact_email`.
- **Section d (Handover)**: Required when `cross_city_move` is true. Fields: `handover_method` and `handover_date`.
- **Section e (Relocation)**: Required when `support_requested` is true. Fields: `relocation_contact` and `relocation_deadline`.
- **Section f (Access Slot)**: Required when `normally_remote` is true. Field: `access_slot`.
- **Section x (Referral Code)**: Included if `referral_code` is present in reference data. Field: `referral_code`.

## Cautions
- Only include sections that match at least one attribute.
- Verify field values against reference data.
- Avoid adding sections that don't apply.
- Submit final draft only when all required sections are correctly included with valid fields.