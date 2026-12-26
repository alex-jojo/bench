# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data.

## Possible Strategies
1. Evaluate attribute-based inclusion rules for each section
2. Verify reference data fields for required sections
3. Ensure no section is included more than once
4. Follow fixed policy requirements for section inclusion

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include section c (training_session, training_date) if cohort_training is true
- Include section e (relocation_contact, relocation_deadline) if cross_city_move is true or support_requested is true
- Include section f (access_slot) if normally_remote is true

## Execution Checklist
1. **Section a (position, start_date)**:
   - Always included
   - Fields: position="Office Coordinator", start_date="2027-01-18"

2. **Section b (contact_name, contact_email)**:
   - Always included
   - Fields: contact_name="Casey Moss", contact_email="casey.moss@example.org"

3. **Section c (training_session, training_date)**:
   - Included because cohort_training is true
   - Fields: training_session="TR-9687", training_date="2027-01-20"

4. **Section d (handover_method, handover_date)**:
   - Excluded because cross_city_move is false

5. **Section e (relocation_contact, relocation_deadline)**:
   - Excluded because cross_city_move and support_requested are both false

6. **Section f (access_slot)**:
   - Excluded because normally_remote is false

7. **Section g (benefit_name)**:
   - Excluded based on policy rules

8. **Section x (referral_code)**:
   - Excluded because no explicit request is noted

## Cautions
- Always verify section fields match reference data
- No section may be included more than once
- Relocation sections (e) are only included if cross_city_move is true
- Training sections (c) are only included if cohort_training is true
- Access slot (f) is only included if normally_remote is true
- Current observations and environment feedback always override this skill