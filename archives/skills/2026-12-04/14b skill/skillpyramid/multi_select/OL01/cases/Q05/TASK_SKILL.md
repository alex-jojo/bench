# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cohort training, remote status, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) when cohort_training is true
3. Include section f (access slot) when normally_remote is true
4. Exclude sections related to equipment (d), relocation (e), and referral codes (x) when their triggering flags are false

## Retrieved Lessons
- Sections a and b are always required (multi-select-ol01-r02, r08, r12)
- Section c is required when cohort_training is true (multi-select-ol01-r12)
- Section f is required when normally_remote is true (multi-select-ol01-r02, r08)
- Section x (referral_code) is excluded when support_requested is false (multi-select-ol01-r02)
- Single incorrect field invalidates entire letter (multi-select-ol01-r20)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email
3. If cohort_training is true, write section c with training_session and training_date
4. If normally_remote is true, write section f with access_slot
5. Verify all fields match reference values exactly
6. Submit when all required sections are correctly included

## Cautions
- Never include duplicate sections
- First write_section call for each required section must have perfect field values
- Section f's access_slot must match reference exactly (date/time format)
- Excluded sections (d, e, x) must not be added when their triggering flags are false
- Always verify against reference sheet for untested flag combinations

Current observations and environment feedback always override this skill.