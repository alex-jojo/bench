# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on employee attributes and reference data fields

## Possible Strategies
1. Always include sections a (position/start date), b (contact info), d (handover method/date), and f (access slot) as they are required unconditionally
2. Include section c (training details) when training_session and training_date are present in reference data
3. Include section e (relocation) only when cross_city_move and support_requested are both true
4. Exclude sections not supported by reference data or policy rules

## Retrieved Lessons
- From multi-select-ol05-r07: Section d is required when company_equipment is true and handover information is present
- From multi-select-ol05-r08: Sections are included based on presence of required fields in reference data, not directly on flags
- From multi-select-ol05-r13: Section a and b are always required regardless of attribute values

## Execution Checklist
1. Verify always-required sections (a, b, d, f) are included
   - Section a: Use position and start_date from reference
   - Section b: Use contact_name and contact_email from reference
   - Section d: Use handover_method and handover_date from reference (triggered by company_equipment=true)
   - Section f: Use access_slot from reference
2. Check for training details (section c) when training_session and training_date are present in reference
3. Exclude section e (relocation) since cross_city_move=false
4. Do not include sections for benefits or referral codes unless explicitly required by policy (not observed in this case)
5. Submit when all required sections are correctly written

## Cautions
- Strictly follow the company's section inclusion policy - duplicate sections or incorrect fields invalidate the letter
- Do not assume flag-driven inclusion without explicit reference data fields
- Section e (relocation) requires both cross_city_move and support_requested to be true for inclusion
- Training sections (c) depend on reference data fields, not just the cohort_training flag

Current observations and environment feedback always override this skill.