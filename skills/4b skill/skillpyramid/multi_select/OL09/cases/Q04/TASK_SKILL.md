# Onboarding Letter Section Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes and work order flags, ensuring all fields match the reference data.

## Possible Strategies
1. Identify required sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Include always-required sections (position/start date, contact info)
3. Include attribute-specific sections (training, handover, relocation)
4. Validate that each section is included exactly once with correct field values

## Retrieved Lessons
- **Attribute-based inclusion**: Sections are included based on specific attributes (cohort_training, cross_city_move, support_requested)
- **Always-required sections**: Position/start date (a) and contact info (b) are always included
- **Training section (c)**: Included when cohort_training is true
- **Handover section (d)**: Included when support_requested is true
- **Relocation section (e)**: Included when cross_city_move or support_requested is true
- **Access slot section (f)**: Included when normally_remote is true

## Execution Checklist
1. Check work order flags for cohort_training (true), company_equipment (true), cross_city_move (false), support_requested (false), normally_remote (false)
2. Include section a (position/start date) with values from reference data
3. Include section b (contact info) with values from reference data
4. Include section c (training session) with values from reference data
5. Exclude section d (handover) as support_requested is false
6. Exclude section e (relocation) as cross_city_move and support_requested are false
7. Exclude section f (access slot) as normally_remote is false
8. Verify all included sections have correct field values from reference data
9. Call submit when all required sections are included with correct fields

## Cautions
- Attribute-based decisions may conflict with reference data values
- Always verify field values against the provided reference
- Sections with no applicable attributes should be excluded
- The policy allows sections to be required based on up to two attributes
- The draft must contain exactly the required sections with correct fields
- The episode allows 12 calls, including rejected calls and submission
- Current observations and environment feedback always override this skill