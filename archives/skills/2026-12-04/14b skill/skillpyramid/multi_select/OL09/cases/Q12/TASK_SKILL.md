# Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding Letter Section Inclusion based on employee attributes (cross_city_move, cohort_training, company_equipment, normally_remote, support_requested)

## Possible Strategies
1. Evaluate each catalog section against policy rules using employee attributes
2. Write required sections with correct field values from work_order.reference
3. Submit when all required sections are correctly included

## Retrieved Lessons
- From multi-select-ol09-r01: Cross-city move (true) triggers relocation sections (e)
- From multi-select-ol09-r02: Cohort training (true) requires training sections (c), company equipment (true) requires handover sections (d)
- From multi-select-ol09-r15: Normally remote (true) affects access slot section (f), cross_city_move (false) excludes relocation sections

## Execution Checklist
1. Always include sections a (position/start_date) and b (contact info)
2. Include section c (training details) if cohort_training is true
3. Include section d (handover details) if company_equipment is true
4. Include section e (relocation details) if cross_city_move is true
5. Include section f (access slot) if normally_remote is true
6. Verify all fields are populated from work_order.reference:
   - a: position, start_date
   - b: contact_name, contact_email
   - c: training_session, training_date
   - d: handover_method, handover_date
   - e: relocation_contact, relocation_deadline
   - f: access_slot
7. Avoid duplicate sections and ensure exactly one copy of each required section
8. Call submit() when all required sections are correctly included

## Cautions
- Must verify field values against work_order.reference to avoid incorrect values
- Avoid duplicate sections which nullify credit
- Section inclusion depends on exact attribute combinations (e.g., cross_city_move overrides support_requested for relocation sections)
- A single example cannot confirm universal rules - always verify against current work_order

Current observations and environment feedback always override this skill.