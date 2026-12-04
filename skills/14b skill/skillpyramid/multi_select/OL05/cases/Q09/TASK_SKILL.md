# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes and reference data

## Possible Strategies
1. Always include sections a (position/start date), b (contact info), d (handover method/date), and f (access slot) as they are required regardless of attributes
2. Include section e (relocation contact/deadline) when cross_city_move is true
3. Verify reference data fields are present before including sections
4. Exclude sections not explicitly required by policy or reference data

## Retrieved Lessons
- From multi-select-ol05-r06: Sections a, b, d, and f are always required when their corresponding reference data fields are present
- From multi-select-ol05-r17: Section e is required when cross_city_move is true
- From multi-select-ol05-r08: Sections are included based on presence of required fields in reference data, not directly on flags

## Execution Checklist
1. Parse work_order flags: cross_city_move=true, support_requested=true, company_equipment=false, normally_remote=false
2. Verify reference data contains:
   - position, start_date (section a)
   - contact_name, contact_email (section b)
   - handover_method, handover_date (section d)
   - access_slot (section f)
   - relocation_contact, relocation_deadline (section e)
3. Write sections a, b, d, e, f using fields from reference data
4. Submit when all required sections are included with correct field values

## Cautions
- Always verify reference data fields are present before including sections
- Section e is only required when cross_city_move is true
- Do not assume flag-based inclusion for sections not explicitly supported by policy
- Incorrect field values from work_order will invalidate the letter despite correct section selection

Current observations and environment feedback always override this skill.