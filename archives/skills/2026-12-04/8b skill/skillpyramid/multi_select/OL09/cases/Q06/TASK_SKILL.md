# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from reference data
3. Execute write_section for each required section
4. Submit the completed letter

## Retrieved Lessons
- Use employee attributes to determine section inclusion (multi-select-ol09-r15)
- Reuse foundational sections for consistency (multi-select-ol09-r14)
- Apply fixed policy for section inclusion decisions (multi-select-ol09-r09)

## Execution Checklist
1. Verify normally_remote is true (current observation confirms this)
2. Write section "a" (Position & Start Date) with:
   - Position: Design Assistant
   - Start Date: 2027-02-15
3. Write section "b" (Contact Information) with:
   - Contact Name: Sam Dale
   - Contact Email: sam.dale@example.org
4. Write section "f" (Access Slot) with:
   - Access Slot: 2027-02-15 09:30 UTC
5. Confirm no other sections are required (cohort_training, company_equipment, cross_city_move, and support_requested are all false)
6. Call submit() when all required sections are correctly written

## Cautions
- Ensure sections a and b are included exactly once
- Verify section f appears only when normally_remote is true
- Check for no duplicate sections or missing required elements
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.