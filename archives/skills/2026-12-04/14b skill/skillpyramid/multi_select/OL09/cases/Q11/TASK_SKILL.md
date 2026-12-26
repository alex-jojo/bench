# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (cross_city_move, company_equipment, normally_remote) and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details)
2. Include section d (handover method/date) when company_equipment is true
3. Include section e (relocation contact/deadline) when cross_city_move is true
4. Include section f (access slot) when normally_remote is true
5. Verify all field values against work_order.reference

## Retrieved Lessons
- From multi-select-ol09-r14: Sections a and b are always required regardless of attributes
- From multi-select-ol09-r10: Section d is required when company_equipment is true
- From multi-select-ol09-r01: Section e is required when cross_city_move is true
- From multi-select-ol09-r15: Section f is required when normally_remote is true

## Execution Checklist
1. Parse work_order.flags for attribute values
2. Map attributes to required sections:
   - Always include a and b
   - Include d if company_equipment is true
   - Include e if cross_city_move is true
   - Include f if normally_remote is true
3. For each required section:
   - Use write_section with exact field names from the catalog
   - Populate fields using values from work_order.reference
   - Verify field values match reference data exactly
4. Submit draft when all required sections are correctly included

## Cautions
- Must use exact field values from work_order.reference
- Duplicate sections earn zero credit
- Incorrect field values invalidate entire section
- Single example cannot confirm universal rules - verify against multiple trajectories if possible

Current observations and environment feedback always override this skill.