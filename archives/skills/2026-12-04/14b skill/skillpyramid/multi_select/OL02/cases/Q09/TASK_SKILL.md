# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional inclusion of onboarding letter sections based on work order flags and reference data validation.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details)
2. Include section e (relocation support) when both cross_city_move and support_requested are true
3. Exclude sections c (training), d (handover), and f (access slot) as their triggering flags (cohort_training, company_equipment, normally_remote) are false
4. Validate all field values against reference data exactly

## Retrieved Lessons
- From onboarding-letter-section-inclusion-policy: Sections a and b are always required, and section e is triggered by both cross_city_move and support_requested being true
- From multi-select-ol02-r01: Section e (relocation details) is required when cross_city_move and support_requested are both true
- From multi-select-ol02-r07: Section d (handover) is only required when cross_city_move is true, but company_equipment is false here

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. Write section e with relocation_contact and relocation_deadline from reference data
4. Confirm no other sections are required based on flag combinations
5. Submit when all required sections are correctly included

## Cautions
- Must strictly follow the company's section inclusion policy
- Incorrect field values (e.g., wrong dates) invalidate sections even if included correctly
- Duplicate sections earn zero credit
- Section e is only required when both cross_city_move and support_requested are true

Current observations and environment feedback always override this skill.