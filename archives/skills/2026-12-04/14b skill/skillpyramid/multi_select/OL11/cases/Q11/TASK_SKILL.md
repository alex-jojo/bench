# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags (company_equipment, cross_city_move, normally_remote) and populating fields from reference data.

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Include section e (relocation info) when cross_city_move is true
3. Include section d (equipment handover) when company_equipment is true
4. Include section f (access slot) when normally_remote is true
5. Verify all field values match reference data exactly

## Retrieved Lessons
- Cross-city move (true) triggers relocation section (e) with relocation_contact and relocation_deadline fields
- Normally_remote (true) requires access_slot section (f) with exact date/time from reference
- Company_equipment (true) necessitates handover_method and handover_date in section d
- Mandatory sections a and b must be included regardless of attributes

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email
3. If cross_city_move is true, write section e with relocation_contact and relocation_deadline
4. If company_equipment is true, write section d with handover_method and handover_date
5. If normally_remote is true, write section f with access_slot
6. Ensure no duplicate sections are added
7. Verify all field values match reference data exactly
8. Submit when all required sections are correctly included

## Cautions
- Field values must match reference data exactly (e.g., "Chris Lane" not "Chris Lane ")
- Duplicates will invalidate the letter
- Missing required sections based on attribute combinations will fail the task
- Always verify section e fields when cross_city_move is true
- Confirm section f inclusion when normally_remote is true

Current observations and environment feedback always override this skill.