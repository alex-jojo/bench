# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required onboarding letter sections based on employee attributes and work order flags.

## Possible Strategies
1. Evaluate each section's inclusion criteria against employee attributes and work order flags
2. Map section fields to work order data
3. Submit complete letter with correct sections

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact info)
- Include section d (handover details) when cross_city_move is true
- Include section e (relocation details) when cross_city_move and support_requested are true
- Include section f (access slot) when normally_remote is false
- Exclude sections c (training) when cohort_training is false
- Exclude sections g (benefits) when not explicitly required by attributes

## Execution Checklist
1. Check if cross_city_move is true → include section d
2. Check if support_requested is true → include section e
3. Check if normally_remote is false → include section f
4. Always include section a (position/start date)
5. Always include section b (contact info)
6. Map fields from work order to section requirements
7. Call write_section for each required section with correct fields
8. Call submit() after all required sections are correctly included

## Cautions
- Only use attributes and flags from current work order
- Verify field mappings match section requirements
- Avoid duplicate sections (exactly one copy required)
- Current observations and environment feedback always override this skill