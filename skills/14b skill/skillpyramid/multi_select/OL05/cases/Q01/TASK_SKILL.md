# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-section-inclusion for onboarding letters based on employee flags and reference data fields

## Possible Strategies
Evaluate each catalog section against the employee's flags using the company's inclusion policy, adding only sections that meet the criteria:
1. Always include sections with required fields present in the reference data (position/start date, contact info, handover method/date, access slot)
2. Conditionally include sections based on flag states (e.g., relocation sections when cross_city_move and support_requested are true)
3. Exclude sections not triggered by flag states or missing reference data

## Retrieved Lessons
- From multi-select-ol05-r08: Sections are included based on the presence of required fields in the reference data (e.g., position/start date, contact info) rather than directly on flag states.
- From multi-select-ol05-r13: Section inclusion must strictly follow policy rules, with sections like benefit name excluded when support_requested is false despite reference data presence.
- From multi-select-ol05-r03: Handover method/date (section d) is always required when reference data is present, regardless of normally_remote flag.

## Execution Checklist
1. Parse employee flags from work_order (all false in this case)
2. Check reference data for required fields:
   - position, start_date → include section a
   - contact_name, contact_email → include section b
   - training_session, training_date → include section c
   - handover_method, handover_date → include section d
   - access_slot → include section f
3. Evaluate conditional sections:
   - cross_city_move and support_requested both false → exclude section e (relocation)
   - company_equipment false → exclude equipment-related sections
4. Write required sections using write_section with exact field values from reference data
5. Submit when all required sections are correctly included

## Cautions
- Must strictly follow policy rules for section inclusion; incorrect or duplicate sections result in zero credit
- Field values must exactly match work_order reference data
- Flags like support_requested and cross_city_move determine conditional sections but do not override reference data presence
- A single episode cannot confirm always/never rules; rely on observed patterns from retrieved skills

Current observations and environment feedback always override this skill.