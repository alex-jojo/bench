# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes like remote work status, equipment needs, and relocation support requirements.

## Possible Strategies
1. Use foundational sections for position/start date and contact info
2. Add conditional sections based on employee attributes
3. Ensure exact field name matches in write_section calls
4. Avoid duplicate sections
5. Verify all required sections are included

## Retrieved Lessons
- Use position-start-date-contact-info for foundational sections (always required)
- Add Section C (Training Session & Date) when cohort_training is true
- Add Section D (Handover Method & Date) when normally_remote is true
- Add Section E (Relocation Support) when support_requested is true and cross_city_move is true
- Add Section F (Access Slot) when normally_remote is true
- Add Section G (Company Equipment) when company_equipment is true

## Execution Checklist
1. Write Section A (Position/Start Date) using position and start_date from reference
2. Write Section B (Contact Info) using contact_name, contact_email from reference
3. Since cohort_training is true, write Section C with training_session and training_date
4. Since normally_remote is true, write Section F with access_slot
5. Since support_requested and cross_city_move are true, write Section E with relocation_contact and relocation_deadline
6. Since company_equipment is true, write Section G with benefit_name and referral_code
7. Submit the completed draft

## Cautions
- Ensure exact field name matches in write_section calls
- Avoid duplicate sections
- Verify all required sections are included
- Correct field values must match reference data
- Reserve one call to submit the final draft

Current observations and environment feedback always override this skill.