# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and include them with correct field values from the work order reference.

## Possible Strategies
1. Identify required sections using attribute-based inclusion rules
2. Verify section fields match reference data
3. Ensure no section is included more than once
4. Use the write_section tool to add required sections
5. Submit the letter when all required sections are correctly included

## Retrieved Lessons
- Always include section a (position, start_date) and section b (contact_name, contact_email)
- Include section c (training_session, training_date) only if cohort_training is true
- Include section d (handover_method, handover_date) only if cross_city_move is true
- Include section e (relocation_contact, relocation_deadline) if cross_city_move is true or support_requested is true
- Include section f (access_slot) only if normally_remote is true
- Exclude section g (benefit_name) and section x (referral_code) unless explicitly requested

## Execution Checklist
1. Check employee attributes from work_order.flags:
   - cohort_training: false
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Verify required sections:
   - Section a (always required): position="Office Coordinator", start_date="2027-01-25"
   - Section b (always required): contact_name="Robin Hale", contact_email="robin.hale@example.org"

3. Write required sections using write_section:
   - write_section("a", {"position": "Office Coordinator", "start_date": "2027-01-25"})
   - write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})

4. Submit the letter when all required sections are correctly included:
   - submit()

## Cautions
- Only include sections that match attribute-based rules
- Use field values directly from work_order.reference
- Do not include section e (relocation_contact) since cross_city_move is false and support_requested is false
- Do not include section c (training_session) since cohort_training is false
- Do not include section d (handover_method) since cross_city_move is false
- Do not include section f (access_slot) since normally_remote is false
- Current observations and environment feedback always override this skill