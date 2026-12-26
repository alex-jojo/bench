# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-based section inclusion logic to generate a complete onboarding letter with required sections and correct field values.

## Possible Strategies
1. Identify required sections using attribute combinations
2. Map reference data to section fields
3. Validate section inclusion against policy constraints

## Retrieved Lessons
- Always include sections a (position, start_date) and b (contact_name, contact_email)
- Include conditional sections based on attribute values:
  - Section c (training_session, training_date) if cohort_training is true
  - Section d (handover_method, handover_date) if cross_city_move is true
  - Section e (relocation_contact, relocation_deadline) if cross_city_move or support_requested is true
  - Section f (access_slot) if normally_remote is true
  - Section x (referral_code) if support_requested is true

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. Write section c with training_session and training_date from reference data
4. Write section d with handover_method and handover_date from reference data
5. Write section e with relocation_contact and relocation_deadline from reference data
6. Write section f with access_slot from reference data
7. Write section x with referral_code from reference data

## Cautions
- No section may be included more than once
- Section fields must match reference data exactly
- Relocation sections (e) are only included when cross_city_move is true
- Training sections (c) are only included when cohort_training is true
- Access slot (f) is only included when normally_remote is true
- Referral code (x) is only included when support_requested is true

Current observations and environment feedback always override this skill.