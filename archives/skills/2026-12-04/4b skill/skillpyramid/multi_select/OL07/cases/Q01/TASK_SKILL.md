# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required onboarding letter sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using flag-based inclusion rules
2. Extract field values from reference data
3. Generate write_section calls for required sections
4. Submit the letter when all required sections are correctly included

## Retrieved Lessons
- **Flag-based inclusion**: Sections are required based on specific flags (e.g., cross_city_move, normally_remote)
- **Field accuracy**: All field values must match reference data exactly
- **Always-required sections**: Sections a (position/start date) and b (contact info) are always required

## Execution Checklist
1. Check if cross_city_move is true → include section e (relocation details)
2. Check if support_requested is true → include section e (relocation details)
3. Check if company_equipment is true → include section d (handover method)
4. Check if normally_remote is true → include section f (access slot)
5. Check if cohort_training is true → include section c (training details)
6. Check if cross_city_move is true → include section g (cross-city logistics)
7. Always include sections a (position/start date) and b (contact info)
8. For each required section, extract field values from reference data
9. Call write_section for each required section with correct field values
10. Call submit() after all required sections are correctly included

## Cautions
- Flags override reference data for section inclusion
- Field values must match reference data exactly
- Always-required sections (a and b) must be included regardless of flags
- If a section is included but has incorrect field values, it will fail the task
- The policy allows for alternative explanations if multiple attributes apply to a section