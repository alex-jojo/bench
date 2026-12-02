# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with conditional sections based on employee attributes, reusing foundational sections for all employees.

## Possible Strategies
1. Reuse always-required-sections for foundational content (sections a and b)
2. Add conditional sections based on attribute triggers:
   - Section c (training) if cohort_training is true
   - Section e (relocation) if cross_city_move and support_requested are true
   - Section d (remote setup) if normally_remote is true
   - Section f (equipment) if company_equipment is true

## Retrieved Lessons
- Always include sections a and b through reuse
- Write section c with training details when cohort_training is true
- Write section e with relocation fields when cross_city_move is true
- Write section d with support details when support_requested is true
- Avoid duplicate sections and ensure field values match reference data exactly

## Execution Checklist
1. [reuse skill: always-required-sections] - Include sections a (position/start date) and b (contact details)
2. If `cohort_training: true` - write section "c" with fields: training_session, training_date
3. If `cross_city_move: true` and `support_requested: true` - write section "e" with fields: relocation_contact, relocation_deadline
4. If `normally_remote: true` - write section "f" with fields: access_slot
5. If `company_equipment: true` - write section "d" with fields: benefit_name, referral_code
6. Validate all sections have correct fields from reference data
7. Call submit() when all required sections are correctly included

## Cautions
- Do not include sections without proper attribute triggers
- Ensure field values exactly match reference data
- Avoid duplicate sections in the draft
- Submit only after verifying all required sections are present
- The current observation shows cross_city_move and support_requested are both true, triggering section e

Current observations and environment feedback always override this skill.