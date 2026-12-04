# Onboarding Letter Section Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by implementing the company's section inclusion policy based on work order attributes and reference data

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Conditionally include sections based on attribute values:
   - Section c (training details) if cohort_training is true
   - Section d (handover method/date) if company_equipment is true
   - Section e (relocation details) if cross_city_move or support_requested is true
   - Section f (access slot) if normally_remote is true

## Retrieved Lessons
- Always include sections a and b regardless of attributes (from multi-select-ol07-r01, r02, r04)
- Section f (access slot) is required when normally_remote is true (from multi-select-ol07-r04)
- Section e (relocation details) requires either cross_city_move or support_requested to be true (from multi-select-ol07-r02)
- Sections not triggered by attributes must be excluded (from onboarding-letter-section-inclusion-policy)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cohort_training is true, write section c with training_session and training_date
4. If company_equipment is true, write section d with handover_method and handover_date
5. If cross_city_move or support_requested is true, write section e with relocation_contact and relocation_deadline
6. If normally_remote is true, write section f with access_slot
7. Submit when all required sections are written with correct fields

## Cautions
- Must strictly follow policy rules to avoid missing or extra sections
- Field values must exactly match work order reference data
- Duplicates or unrequired sections will result in task failure
- Verify all attribute conditions before writing conditional sections

Current observations and environment feedback always override this skill.