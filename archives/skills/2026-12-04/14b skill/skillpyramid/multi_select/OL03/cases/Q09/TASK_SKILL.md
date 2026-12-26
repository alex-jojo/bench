# Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on company policy and employee attributes (cross_city_move, support_requested, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section e (relocation details) when both cross_city_move and support_requested are true
3. Include section f (access slot) when normally_remote is true
4. Include section c (training details) only when cohort_training is true
5. Exclude sections d (handover) and g (benefit) when company_equipment is false and benefit_name is not explicitly required

## Retrieved Lessons
- From multi-select-ol03-r15: Sections a and b are always required, and section e is triggered by both cross_city_move and support_requested being true
- From multi-select-ol03-r02: Section f is conditionally required based on normally_remote status
- From multi-select-ol03-r12: Section e must include relocation_contact and relocation_deadline fields when triggered

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. If cross_city_move and support_requested are both true:
   - Write section e with relocation_contact and relocation_deadline
4. If normally_remote is true:
   - Write section f with access_slot
5. If cohort_training is true:
   - Write section c with training_session and training_date
6. Do not include sections d or g unless company_equipment is true or benefit_name is explicitly required
7. Submit when all required sections are correctly written once

## Cautions
- Duplicate sections or missing required sections result in zero credit
- Field values must exactly match reference data (e.g., use "Jo Vale" not "Jo")
- Section e requires both cross_city_move and support_requested to be true (not just one)
- Normally_remote=false excludes section f even if access_slot data exists
- Company_equipment=false excludes section d regardless of handover_method data

Current observations and environment feedback always override this skill.