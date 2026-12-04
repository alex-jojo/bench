# Onboarding Letter Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on employee attributes and company policy

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Evaluate conditional sections based on flags:
   - Include section f (access slot) if access_slot is present in reference data
   - Include section c (training details) if cohort_training is true
   - Include section e (relocation info) if support_requested is true
   - Include section d (handover details) if company_equipment is true
   - Include section g (relocation contact) if cross_city_move is true

## Retrieved Lessons
- Always include sections a and b regardless of flags (multi-select-ol12-r05, r09, r11)
- Section f is conditionally required based on access_slot presence (r11 shows inclusion when normally_remote is false)
- Relocation sections (e/g) require support_requested or cross_city_move to be true (r05, r18)
- Company equipment sections (d) require company_equipment to be true (r11)
- Training sections (c) require cohort_training to be true (r09)

## Execution Checklist
1. Verify presence of universal fields (position, start_date, contact_name, contact_email)
2. Write section a with position and start_date from reference
3. Write section b with contact_name and contact_email from reference
4. Check if access_slot exists in reference - if yes, write section f with access_slot
5. Check if cohort_training is true - if yes, write section c with training details
6. Check if support_requested is true - if yes, write section e with relocation info
7. Check if company_equipment is true - if yes, write section d with handover details
8. Check if cross_city_move is true - if yes, write section g with relocation contact
9. Ensure no duplicate sections are added
10. Call submit() when all required sections are correctly included

## Cautions
- Never include benefit name sections (y) unless explicitly required by policy
- Section f inclusion depends on access_slot presence, not normally_remote flag
- Relocation sections (e/g) require specific flag combinations (support_requested or cross_city_move)
- Verify all field values against work_order.reference to avoid errors
- Strictly follow policy rules to avoid incorrect section inclusion

Current observations and environment feedback always override this skill.