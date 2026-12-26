# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cohort training, equipment, cross-city move, support requests, remote status) using policy-derived criteria

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training info) when `cohort_training` is true
3. Include section d (handover method/date) when `company_equipment` is true
4. Include section e (relocation info) when `support_requested` is true
5. Include section f (access slot) when `normally_remote` is true

## Retrieved Lessons
- From multi-select-ol06-r20: Sections a and b are always required, section e is included with `support_requested: true`, section f is included with `normally_remote: false` (but in this case `normally_remote: true` so f is included based on multi-select-ol06-r01)
- From multi-select-ol06-r01: Section d is required with `company_equipment: true`, section e is included with either `cross_city_move` or `support_requested` true (here `support_requested: true` triggers e)
- From onboarding-section-inclusion-policy: Sections must be included based on flag states and reference data fields

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If `cohort_training: true`, write section c with training_session and training_date
4. If `company_equipment: true`, write section d with handover_method and handover_date
5. If `support_requested: true`, write section e with relocation_contact and relocation_deadline
6. If `normally_remote: true`, write section f with access_slot
7. Verify all required sections are included exactly once
8. Call submit() when all required sections are correctly included

## Cautions
- Strictly follow policy rules to avoid incorrect section inclusion or field values
- Duplicate sections or missing required sections result in failure
- Section x (referral code) is not required here despite being in reference
- Section g (benefit info) is not required unless explicitly triggered by policy

Current observations and environment feedback always override this skill.