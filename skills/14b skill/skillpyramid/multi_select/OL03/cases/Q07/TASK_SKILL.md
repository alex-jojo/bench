# Onboarding Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cross_city_move, support_requested, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section e (relocation details) when cross_city_move is true
3. Include section f (access slot) when normally_remote is true
4. Include section c (training details) when cohort_training is true
5. Include section d (handover) when company_equipment is true

## Retrieved Lessons
- From multi-select-ol03-r02: Sections a and b are always required. Section e is required if cross_city_move or support_requested is true. Section f is required if normally_remote is true.
- From multi-select-ol03-r15: Section e requires both cross_city_move and support_requested to be true (but this conflicts with other rules)
- From multi-select-ol03-r09: Section b is required when cross_city_move is true

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. If cross_city_move is true, write section e with relocation_contact and relocation_deadline from reference
4. If normally_remote is true, write section f with access_slot from reference
5. If cohort_training is true, write section c with training_session and training_date from reference
6. If company_equipment is true, write section d with handover_method and handover_date from reference
7. Submit when all required sections are correctly included

## Cautions
- Conflicting rules exist for section e (some require both cross_city_move and support_requested, others just cross_city_move)
- Section e may be required even if support_requested is false when cross_city_move is true
- Extra or duplicate sections invalidate the letter
- Incorrect field values in any section invalidate that section even if the ID is correct

Current observations and environment feedback always override this skill.