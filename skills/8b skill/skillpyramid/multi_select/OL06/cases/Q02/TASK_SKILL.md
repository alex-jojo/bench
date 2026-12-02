# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating them with reference data from the work order.

## Possible Strategies
1. Always include sections a (Position & Start Date) and b (Contact Information) using core employee details
2. Include section c (Training) when cohort_training is true
3. Exclude conditional sections d, e, f, g based on attribute values
4. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- Sections a and b are always required (from onboarding-essential-sections)
- Section c (Training) is required when cohort_training is true (from multi-select-ol06-r09)
- Section d (Handover) is excluded when company_equipment is false (from multi-select-ol06-r08)
- Section e (Relocation) is excluded when support_requested is false (from multi-select-ol06-r08)
- Section f (Access Slot) is excluded when normally_remote is false (from multi-select-ol06-r09)
- Section g (Benefit) is excluded unless explicitly requested (from multi-select-ol06-r15)

## Execution Checklist
1. Verify cohort_training flag is true (current value: true)
2. Write section a with position "Office Coordinator" and start date "2027-01-18"
3. Write section b with contact name "Casey Moss" and email "casey.moss@example.org"
4. Write section c with training_session "TR-9687" and training_date "2027-01-20"
5. Confirm no duplicate sections in draft
6. Call submit() when all required sections are included

## Cautions
- Do not include sections d, e, f, or g as they are excluded by attribute values
- Verify all fields match reference data exactly
- Ensure sections a and b are always included
- Monitor calls_left to ensure submission occurs within 12 calls

Current observations and environment feedback always override this skill.