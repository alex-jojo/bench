# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Always include sections a (Position & Start Date) and b (Contact Information) from core employee details
2. Include section f (Access Slot) when normally_remote is true
3. Verify all required fields match reference data exactly
4. Submit the letter once all required sections are correctly written

## Retrieved Lessons
- Sections a and b are always required (from multi-select-ol06-r08 and onboarding-essential-sections)
- Section f is required when normally_remote is true (from multi-select-ol06-r08)
- Sections c, d, e, and g are conditionally included based on specific flags (from multi-select-ol06-r15)
- Must avoid duplicates and ensure exact field value matches (from multi-select-ol06-r09)

## Execution Checklist
1. Write section "a" with position "Design Assistant" and start date "2027-02-15"
2. Write section "b" with contact name "Sam Dale" and email "sam.dale@example.org"
3. Write section "f" with access slot "2027-02-15 09:30 UTC" since normally_remote is true
4. Verify no duplicate sections exist in the draft
5. Call submit() when all required sections are correctly written

## Cautions
- Do not include sections c, d, or e as their flags are false
- Ensure all fields match reference data exactly
- Avoid adding section g as benefit_name is present but no policy condition is met
- Reserve one call for submit() after verifying all sections

Current observations and environment feedback always override this skill.