# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data.

## Possible Strategies
1. Always include sections a (position, start_date) and b (contact_name, contact_email)
2. Include section d (handover_method, handover_date) if cross_city_move is true
3. Include section e (relocation_contact, relocation_deadline) if cross_city_move is true or support_requested is true
4. Include section f (access_slot) if normally_remote is true
5. Exclude section g (benefit_name) as it's not required by current attributes
6. Exclude section x (referral_code) as it's not explicitly requested

## Retrieved Lessons
- Always required sections: a and b
- Conditional sections: d, e, f
- Relocation sections (e) only included if cross_city_move is true
- Training sections (c) only included if cohort_training is true
- Access slot (f) only included if normally_remote is true

## Execution Checklist
1. **Always Required Sections**:
   - Write section a with position and start_date from reference data
   - Write section b with contact_name and contact_email from reference data

2. **Conditional Sections**:
   - If cross_city_move is true (current value: true):
     - Write section d with handover_method and handover_date from reference data
   - If cross_city_move is true or support_requested is true (current values: true, false):
     - Write section e with relocation_contact and relocation_deadline from reference data
   - If normally_remote is true (current value: true):
     - Write section f with access_slot from reference data

3. **Validation**:
   - Ensure no section is included more than once
   - Verify all section fields match reference data
   - Confirm relocation sections (e) are only included when cross_city_move is true

## Cautions
- Sections are conditional on specific attributes; always verify attribute values
- Once a wrong section is added to the draft, a correct version will not earn credit
- Relocation sections (e) must only be included when cross_city_move is true
- Training sections (c) are not included when cohort_training is false
- Access slot (f) is only included when normally_remote is true
- Current observations and environment feedback always override this skill