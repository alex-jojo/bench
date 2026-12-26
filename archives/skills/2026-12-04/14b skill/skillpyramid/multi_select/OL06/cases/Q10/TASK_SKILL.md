# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on work order flags and reference data fields, reusing rules from multi-select-ol06-r20 and other provisional skills.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) regardless of flags
2. Include section c (training info) when cohort_training is true
3. Include section e (relocation info) when support_requested is true
4. Include section f (access slot) when normally_remote is false
5. Exclude sections d (handover info) when company_equipment is false
6. Verify all included sections have required fields from work_order.reference

## Retrieved Lessons
- From multi-select-ol06-r20: Sections a and b are always required. Section e is included when support_requested is true. Section f is included when normally_remote is false.
- From multi-select-ol06-r01: Section d is included when company_equipment is true. Section e is included when either cross_city_move or support_requested is true.
- From multi-select-ol06-r14: Sections a, b, c, and f are rewarded when their conditions are met (cohort_training=true, normally_remote=true).

## Execution Checklist
1. Parse work_order.flags for cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Check work_order.reference for required fields
3. Write sections:
   - a (position/start_date) always
   - b (contact_name/contact_email) always
   - c (training_session/training_date) if cohort_training=true
   - e (relocation_contact/relocation_deadline) if support_requested=true
   - f (access_slot) if normally_remote=false
4. Verify no duplicate sections are written
5. Call submit() when all required sections are correctly included

## Cautions
- Must strictly follow field-value mapping from work_order.reference
- Duplicate sections automatically invalidate the letter
- Sections may depend on at most two attributes (e.g., cross_city_move + support_requested for section e)
- Do not assume flag-based exclusions without explicit policy confirmation

Current observations and environment feedback always override this skill.