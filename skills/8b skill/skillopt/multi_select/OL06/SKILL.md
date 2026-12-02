

## Core Sections
Always include sections a and b for position/start date and contact information.
- Write section 'a' with position and start_date fields
- Write section 'b' with contact_name and contact_email fields

## Conditional Sections
Include section e for relocation:
- Write section 'e' with relocation_contact and relocation_deadline fields when cross_city_move or support_requested is true
Include section d for equipment:
- Write section 'd' with equipment_details field when company_equipment is true

## Section Selection Rules
When choosing sections:
1. Check all five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Include section 'c' if cohort_training is true
3. Include section 'd' if cross_city_move is true
4. Include section 'e' if support_requested is true
5. Include section 'x' only if referral_code exists in reference data
6. Exclude sections not required by any flag combination

## Validation Rule
Verify all fields in included sections match the work order reference data.
