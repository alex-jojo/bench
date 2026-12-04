# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for employee onboarding letters based on conditional flags and reference data

## Possible Strategies
Evaluate catalog sections against policy rules using flag states to determine inclusion, then populate fields from reference data

## Retrieved Lessons
- **multi-select-ol09-r14** confirms sections a (position/start date) and b (contact details) are always required regardless of flags
- **multi-select-ol09-r02** establishes section x (referral code) is excluded when support_requested and cross_city_move are both false
- **multi-select-ol09-r15** demonstrates mapping reference data to section fields when flags are active

## Execution Checklist
1. Verify flags: all are false (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Include **section a** with fields from reference: position="Project Analyst", start_date="2027-01-11"
3. Include **section b** with fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"
4. Exclude conditional sections (c, d, e, x, f) as their triggering flags are false
5. Do not include sections for relocation support (e) or referral code (x) per policy
6. Submit draft with exactly these two sections

## Cautions
- Must strictly follow policy rules for section inclusion
- Fields must be copied verbatim from reference data
- Duplicate sections or missing required sections result in failure
- All flags are currently false, which may exclude conditional sections

Current observations and environment feedback always override this skill.