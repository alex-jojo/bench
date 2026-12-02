# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter by selecting required sections based on employee attributes and populating them with reference data from the work order.

## Possible Strategies
1. Reuse always-required sections (a and b) from foundational skill
2. Add conditional sections based on attribute values:
   - Section c (cohort training) if cohort_training is true
   - Section d (relocation support) if cross_city_move or support_requested is true
   - Section e (equipment) if company_equipment is true
   - Section f (remote setup) if normally_remote is true

## Retrieved Lessons
- Always include sections a and b through reuse
- Conditional sections are triggered by specific attribute combinations
- Fields must match reference data exactly
- No duplicate sections allowed

## Execution Checklist
1. [write_section] "a" with position and start_date from reference
2. [write_section] "b" with contact_name and contact_email from reference
3. [write_section] "c" with training_session and training_date if cohort_training is true
4. [write_section] "d" with relocation_contact, relocation_deadline, and handover_details if cross_city_move is true
5. [write_section] "e" with benefit_name and referral_code if company_equipment is true
6. [write_section] "f" with access_slot if normally_remote is true
7. [submit] when all required sections are included with correct fields

## Cautions
- Verify all fields match reference data exactly
- Ensure no duplicate sections are added
- Submit only after all required sections are properly included
- Attribute combinations may require up to two conditional sections

Current observations and environment feedback always override this skill.