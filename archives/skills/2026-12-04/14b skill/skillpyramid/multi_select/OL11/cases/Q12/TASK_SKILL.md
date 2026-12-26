# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion and field validation for onboarding letters based on work order attributes (normally_remote, cross_city_move, support_requested, company_equipment, cohort_training)

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include training details if cohort_training is true
   - Include relocation info if cross_city_move and support_requested are true
   - Include access slot if normally_remote is true or cohort_training is true
   - Include equipment handover if company_equipment is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- **onboarding-letter-section-logic**: Provides core logic for conditional section inclusion based on attributes
- **multi-select-ol11-r17**: Cross-city move triggers relocation support sections when support_requested is true
- **multi-select-ol11-r05**: Base logic for onboarding section inclusion rules (position/start date always required, relocation info triggered by cross_city_move)
- **multi-select-ol11-r20**: Defines standard inclusion rules for onboarding letters (contact info required when support_requested is true)
- **multi-select-ol11-r18**: Training details section included when cohort_training is true, access slot included when normally_remote is true

## Execution Checklist
1. Parse work order attributes and reference data
2. Include mandatory sections:
   - Section a (position/start date) - always required
   - Section b (contact info) - required when support_requested is true
3. Include conditional sections based on attributes:
   - Section c (training details) - if cohort_training is true
   - Section d (equipment handover) - if company_equipment is true
   - Section e (relocation info) - if cross_city_move and support_requested are both true
   - Section f (access slot) - if normally_remote is true or cohort_training is true
4. Copy field values verbatim from reference data for all included sections
5. Ensure each required section is included exactly once with correct fields
6. Submit when all required sections are complete

## Cautions
- Must ensure field values are directly copied from work_order.reference without modification
- Duplicate sections or incorrect field values result in zero credit
- Section order is irrelevant but submission must occur after all required sections are written
- Verify that all fields for each section are present in the reference data
- If any section is missing required fields from the reference, it should not be included

Current observations and environment feedback always override this skill.