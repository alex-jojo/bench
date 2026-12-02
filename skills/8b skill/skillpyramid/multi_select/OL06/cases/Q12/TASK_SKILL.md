# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating them with reference data.

## Possible Strategies
1. Identify applicable sections using conditional logic from retrieved skills
2. Map section fields to reference data values
3. Ensure exactly one valid copy of each required section
4. Submit the completed letter within call limits

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Information) from core employee details
- Include section e (Relocation Support) when both cross_city_move and support_requested are true
- Include section f (Access Slot) when normally_remote is true
- Include section d (Handover Details) when company_equipment is true
- Include section c (Training Details) when cohort_training is true
- Exclude section g (Benefit Name) unless explicitly requested

## Execution Checklist
1. Write section "a" with position and start_date from reference data
2. Write section "b" with contact_name and contact_email from reference data
3. Write section "e" with relocation_contact and relocation_deadline (only if cross_city_move and support_requested are true)
4. Write section "f" with access_slot (only if normally_remote is true)
5. Write section "d" with handover_method and handover_date (only if company_equipment is true)
6. Write section "c" with training_session and training_date (only if cohort_training is true)
7. Verify no duplicate sections in draft
8. Submit the completed letter

## Cautions
- Assumes reference data contains all necessary field values
- Requires exact attribute matching to section inclusion rules
- No error handling for missing reference fields
- Limited to 12 total tool calls including submission
- Must not include sections without proper attribute triggers

Current observations and environment feedback always override this skill.