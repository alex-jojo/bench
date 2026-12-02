# Onboarding Letter Section Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes like cross-city move, company equipment, and remote work status.

## Possible Strategies
1. Evaluate each attribute against the policy to determine required sections
2. Use the write_section tool for each required section with correct field values from the reference
3. Include sections for position/start date, contact info, handover method, relocation details, and access slot

## Retrieved Lessons
- Cross-city move (true) requires relocation section (e)
- Normally remote (true) requires access slot section (f)
- Position and contact info (sections a and b) are always required
- Handover method (section d) is required when provided in reference
- Training section (c) is not required when cohort training is false
- Benefits section (g) is not required when support requested is false

## Execution Checklist
1. Check if cross_city_move is true → include section e (relocation)
2. Check if normally_remote is true → include section f (access slot)
3. Always include section a (position/start date)
4. Always include section b (contact info)
5. Include section d (handover method) if provided in reference
6. Verify all fields match reference data
7. Exclude sections not required by attributes or policy

## Cautions
- Ensure no duplicate sections
- Verify field values match reference data
- Avoid adding unneeded sections
- Current observations and environment feedback always override this skill