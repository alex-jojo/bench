# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on work order attributes, specifically when cross_city_move is true.

## Possible Strategies
1. Always include mandatory sections a (position/start date), b (contact details), and f (access slot)
2. Include section e (relocation info) when cross_city_move is true
3. Verify field values are directly copied from work_order.reference without modification
4. Exclude sections not triggered by current attributes (training, equipment, benefits)

## Retrieved Lessons
- **onboarding-letter-section-logic**: Provides framework for conditional section inclusion based on work order attributes
- **multi-select-ol11-r17**: Confirms section e is required when cross_city_move is true
- **multi-select-ol11-r03**: Establishes mandatory sections a, b, and conditional inclusion of e
- **multi-select-ol11-r05**: Clarifies section f is included when normally_remote is false

## Execution Checklist
1. Write section a with fields from reference: position and start_date
2. Write section b with fields: contact_name and contact_email
3. Write section e with fields: relocation_contact and relocation_deadline (only when cross_city_move is true)
4. Write section f with field: access_slot (when normally_remote is false)
5. Verify no duplicate sections are added
6. Submit when all required sections are correctly included

## Cautions
- Must ensure field values are directly copied from work_order.reference without modification
- Avoid duplicate sections as they invalidate the letter
- Verify all required sections are included based on policy rules
- Section f inclusion depends on normally_remote being false
- Exclude sections not triggered by current attributes (training, equipment, benefits)

Current observations and environment feedback always override this skill.