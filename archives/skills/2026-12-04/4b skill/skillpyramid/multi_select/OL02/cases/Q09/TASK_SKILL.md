# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cross-city move, relocation support) and include them with correct field values from the reference data.

## Possible Strategies
1. Identify always-required sections (position, start_date; contact_name, contact_email)
2. Include conditional sections based on attributes:
   - Handover details (cross-city move)
   - Relocation support (cross-city move or support requested)
3. Verify all included sections have correct field values from reference data

## Retrieved Lessons
- Always include position/start_date and contact_name/contact_email
- Include handover details when cross_city_move is true
- Include relocation details when cross_city_move or support_requested is true
- Exclude sections not required by attributes or policy

## Execution Checklist
1. Verify cross_city_move is true (include handover details)
2. Verify support_requested is true (include relocation details)
3. Write always-required sections with field values from reference data
4. Write conditional sections with field values from reference data
5. Ensure no section is included more than once
6. Confirm all included sections have correct field values

## Cautions
- Only include sections when their attributes are true
- Do not include sections not required by policy or attributes
- Field values must exactly match reference data
- Relocation sections (e) are only included when cross_city_move is true
- Training sections (c) are only included when cohort_training is true
- Access slot (f) is only included when normally_remote is true

Current observations and environment feedback always override this skill.