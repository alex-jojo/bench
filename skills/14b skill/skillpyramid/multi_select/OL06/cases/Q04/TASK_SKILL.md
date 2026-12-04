# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters based on work order flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data fields.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) per multi-select-ol06-r20
2. Include section c (training info) when cohort_training is true
3. Include section d (handover method/date) when company_equipment is true
4. Exclude sections e (relocation) and f (access slot) as support_requested=false and normally_remote=false
5. Verify no other sections are required based on reference data

## Retrieved Lessons
- From multi-select-ol06-r20: Sections a and b are always required, section e depends on support_requested, section f depends on normally_remote
- From multi-select-ol06-r01: Section d is required when company_equipment is true
- From onboarding-section-inclusion-policy: Must follow exact rules for conditional sections and avoid duplicates

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. Write section c with training_session and training_date from reference (since cohort_training=true)
4. Write section d with handover_method and handover_date from reference (since company_equipment=true)
5. Verify no other sections are required based on current flags (support_requested=false, normally_remote=false, cross_city_move=false)
6. Submit when all required sections are correctly included without duplication

## Cautions
- Must strictly use field values from work_order.reference without modification
- Duplicate sections earn zero credit
- Incorrect field values invalidate entire sections
- Must follow exact section inclusion rules from company policy
- Never include sections e or f with current flag values

Current observations and environment feedback always override this skill.