# Onboarding Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document generation for employee onboarding letters based on work order flags and company policy

## Possible Strategies
Evaluate work order flags against inclusion rules derived from historical patterns:
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include sections based on flag states:
   - Section c (training details) if cohort_training = true
   - Section d (handover method/date) if company_equipment = true
   - Section e (relocation info) if cross_city_move = true AND support_requested = true
   - Section f (access slot) if normally_remote = true

## Retrieved Lessons
- Always include sections a and b regardless of flags (confirmed in all successful drafts)
- Section e requires both cross_city_move and support_requested to be true (R08, R10)
- Section f depends on normally_remote flag (R04, R13)
- Section d is tied to company_equipment flag (R03, R13)
- Avoid including sections not triggered by any flag or reference data (R08)

## Execution Checklist
1. Verify mandatory sections a and b are included with correct fields from work_order.reference
2. Check cohort_training flag:
   - If true, include section c with training_session and training_date
3. Check company_equipment flag:
   - If true, include section d with handover_method and handover_date
4. Check cross_city_move and support_requested flags:
   - If both true, include section e with relocation_contact and relocation_deadline
5. Check normally_remote flag:
   - If true, include section f with access_slot
6. Ensure no duplicate sections are added to the draft
7. Submit when all required sections are correctly included

## Cautions
- Strict exclusion of duplicate sections (even with correct fields) will disqualify the letter
- Sections may depend on up to two attributes (e.g., cross_city_move + support_requested)
- Fields must be directly copied from work_order.reference without modification
- A single episode cannot confirm "always" or "never" rules - rely on explicit flag triggers

Current observations and environment feedback always override this skill.