# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in onboarding letters based on work order attributes (normally_remote, cross_city_move, support_requested, company_equipment, cohort_training) and ensure exact field value matching from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include access slot if normally_remote is true
   - Include handover method/date if provided in reference data
   - Include training details if cohort_training is true
   - Include relocation info if cross_city_move and support_requested are true
   - Include equipment handover if company_equipment is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- Always include mandatory sections a (position/start date) and b (contact info) regardless of attributes
- Include section f (access slot) when normally_remote is true, using the exact access_slot value from reference data
- Include section d (handover method/date) when handover_method is specified in reference data
- Avoid including sections for relocation support (e) when cross_city_move is false
- Do not include equipment handover (a) when company_equipment is false
- Ensure field values match reference data exactly (e.g., access_slot must be "2027-02-15 09:30 UTC")

## Execution Checklist
1. Write section a with fields: position="Design Assistant", start_date="2027-02-15"
2. Write section b with fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"
3. Write section d with fields: handover_method="courier delivery", handover_date="2027-02-15"
4. Write section f with fields: access_slot="2027-02-15 09:30 UTC"
5. Submit the draft when all required sections are included with correct fields

## Cautions
- Duplicates or incorrect sections result in zero credit
- Field values must exactly match reference data (even if section is correctly included)
- Cannot assume section requirements from other tasks
- Always verify that conditional sections align with current work order flags
- Ensure no sections are included that are not required by the policy rules

Current observations and environment feedback always override this skill.