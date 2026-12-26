# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on employee attributes and populate fields accurately from work order references.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section d (handover details) when company_equipment is true
3. Exclude sections related to relocation (e), training (c), remote access (f), and referral codes (x) based on current flag values
4. Verify field values exactly match work order references

## Retrieved Lessons
- From multi-select-ol01-r12: Sections a, b, and d are required when company_equipment is true
- From multi-select-ol01-r20: Must ensure field values exactly match work order references (e.g., handover_date must be "2027-01-22")
- From multi-select-ol01-r02: Sections c, e, and x are excluded when their triggering flags (cohort_training, cross_city_move/support_requested, referral_code) are false

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email from reference
3. Write section d with handover_method and handover_date from reference
4. Verify no other sections are required based on current flags:
   - cohort_training = false → exclude section c
   - cross_city_move = false and support_requested = false → exclude section e
   - normally_remote = false → exclude section f
   - referral_code is not linked to any required section → exclude section x
5. Submit when all required sections are correctly included

## Cautions
- Must avoid adding sections not required by the policy (e.g., section f when normally_remote is false)
- Must ensure field values exactly match work order reference data (e.g., handover_date must be "2027-01-22")
- Cannot edit or remove sections once added to draft
- Must submit only when all required sections are correctly included

Current observations and environment feedback always override this skill.