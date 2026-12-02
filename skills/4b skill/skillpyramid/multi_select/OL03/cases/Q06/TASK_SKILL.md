# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and work order flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. Analyze employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment)
2. Apply inclusion rules:
   - Always required: position/start_date (a), contact_name/contact_email (b)
   - Conditional inclusion: training (c) when cohort_training = true, relocation (e) when support_requested = true, access_slot (f) when normally_remote = true
3. Exclude sections not mandated by attributes
4. Verify all fields match reference data

## Retrieved Lessons
- Always required sections (a, b) are mandatory regardless of attributes
- Conditional inclusion depends on specific flags (cohort_training, support_requested, normally_remote)
- Relocation sections (e) are excluded when support_requested = false
- Access slot (f) is required when normally_remote = true
- Section x (referral_code) is not required in this context

## Execution Checklist
1. Check employee attributes:
   - cohort_training: false → section c not required
   - cross_city_move: false → relocation sections (e) not required
   - support_requested: false → relocation sections (e) not required
   - normally_remote: true → section f required
   - company_equipment: false → no impact on section inclusion

2. Write required sections:
   - Section a (position/start_date): "Design Assistant", "2027-02-15"
   - Section b (contact_name/contact_email): "Sam Dale", "sam.dale@example.org"
   - Section f (access_slot): "2027-02-15 09:30 UTC"

3. Submit completed letter with exactly the required sections

## Cautions
- Only include sections mandated by policy and attributes
- Verify all field values match reference data exactly
- Avoid duplicates (only one copy of each required section)
- Section inclusion depends solely on attributes, not on employee requests
- Policy overrides attribute-based rules when conflicting
- Current observations and environment feedback always override this skill