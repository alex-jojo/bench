# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, then generate corresponding write_section calls.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes
2. Map work order flags to section requirements
3. Generate write_section calls for required sections

## Retrieved Lessons
- multi-select-ol11-r13: Sections a, b, c, e, f are required when cohort_training, cross_city_move, and normally_remote are true
- multi-select-ol11-r05: Cross-city move (true) requires relocation section (e), cohort training (true) requires training section (c), and normally_remote (true) requires access slot (f)
- multi-select-ol11-r18: Always required sections (a, b) and conditional sections (d, f) based on flags

## Execution Checklist
1. Verify cohort_training is true → include section c (training)
2. Verify cross_city_move is true → include section e (relocation)
3. Verify normally_remote is true → include section f (access slot)
4. Always include sections a (position/start date) and b (contact info)
5. Exclude sections d (handover) and g (benefit) as they are not required under current flags
6. Use reference data fields for each section
7. Call submit after all required sections are correctly written

## Cautions
- Ensure no duplicate sections
- Verify field values match reference data
- Avoid missing required sections
- Current observations and environment feedback always override this skill