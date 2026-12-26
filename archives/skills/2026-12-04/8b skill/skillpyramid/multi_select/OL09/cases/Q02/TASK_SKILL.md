# Onboarding Letter Section Allocator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes, ensuring correct section inclusion and field accuracy when cohort training is specified.

## Possible Strategies
1. Reuse foundational sections a and b for position/start date and contact info
2. Add conditional section C for cohort training when true
3. Validate all sections against reference data
4. Submit final draft with exactly one copy of each required section

## Retrieved Lessons
- Use always-required-sections-a-b for mandatory sections
- Include section C when cohort_training is true
- Ensure no duplicate sections or missing required elements
- Verify field values match reference data

## Execution Checklist
1. Write section "a" (Position & Start Date) with:
   - position: "Office Coordinator"
   - start_date: "2027-01-18"

2. Write section "b" (Contact Name & Email) with:
   - contact_name: "Casey Moss"
   - contact_email: "casey.moss@example.org"

3. Since cohort_training is true, write section "c" (Training Details) with:
   - training_session: "TR-9687"
   - training_date: "2027-01-20"

4. Confirm no other sections are required (cross_city_move/false, support_requested/false, etc.)

5. Submit the draft with exactly three sections

## Cautions
- Do not add sections for false attributes (company_equipment, cross_city_move, etc.)
- Ensure all fields match reference data exactly
- No section may appear more than once in the draft
- Submit only after verifying all required sections are present

Current observations and environment feedback always override this skill.