

## Section Inclusion Policy

Evaluate each catalog section against the work order's flags using these rules:
- **Section a**: Always required
- **Section b**: Always required
- **Section c**: Required if `cohort_training` is true
- **Section d**: Required if `cross_city_move` is true
- **Section e**: Required if `support_requested` is true
- **Section f**: Always required
- **Section x**: Required if `referral_code` is present

Check against all five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion. Use the reference sheet to confirm conditional requirements.

## Field Value Verification

Double-check all field values against the work order's reference data. Ensure exact string matches with no typos, date format errors, or missing fields. Discard sections with any incorrect values.

## Flag Mapping Guidelines

Create a mapping table linking sections to their trigger conditions:
- Section C (Training Info): `cohort_training` = true
- Section D (Relocation): `cross_city_move` = true
- Section E (Support): `support_requested` = true
- Section X (Referral): `referral_code` present

## Avoid Duplicate Sections

Check the draft before writing a new section. Only one copy of each required section may be included. Duplicates disqualify the letter.
