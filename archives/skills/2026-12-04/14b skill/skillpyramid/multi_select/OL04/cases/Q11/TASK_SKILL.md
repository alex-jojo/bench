# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-section-inclusion for onboarding letters based on employee flags and reference data fields

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Include section d (Equipment Issuance) when company_equipment is true
3. Include section f (Access Slot) when normally_remote is true
4. Exclude section e (Relocation Support) since support_requested is false
5. Exclude section c (Training Details) since cohort_training is false

## Retrieved Lessons
- onboarding-letter-section-policy: Universal rule logic for section inclusion based on flag combinations
- onboarding-section-inclusion-policy: Abstract conditional rules for section inclusion based on flag logic
- multi-select-ol04-r05: Confirmed that section d is included when company_equipment is true, and section f when normally_remote is true
- multi-select-ol04-r11: Confirmed that duplicate sections invalidate the letter and all required sections must be present once

## Execution Checklist
1. Verify company_equipment is true → include section d with handover_method and handover_date from reference
2. Verify normally_remote is true → include section f with access_slot from reference
3. Always include section a with position and start_date from reference
4. Always include section b with contact_name and contact_email from reference
5. Confirm support_requested is false → exclude section e
6. Confirm cohort_training is false → exclude section c
7. Ensure no duplicate sections are added
8. Call submit() when all required sections are correctly included

## Cautions
- Must strictly follow flag-to-section mapping rules
- Fields must be copied verbatim from work_order.reference
- No assumptions about unmentioned flags (cohort_training, support_requested)
- Duplicate sections invalidate the letter even if fields are correct
- Missing required sections prevent task success regardless of other correct inclusions

Current observations and environment feedback always override this skill.