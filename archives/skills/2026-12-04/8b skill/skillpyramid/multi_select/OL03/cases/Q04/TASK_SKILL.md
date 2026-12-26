# Onboarding Letter Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes like training needs and equipment provision, using reference data for field values.

## Possible Strategies
1. Identify mandatory sections A and B through reuse
2. Add conditional sections D and C based on true flags
3. Verify field values match reference data
4. Submit the complete letter

## Retrieved Lessons
- Use position-start-date-contact-info for foundational sections A and B
- Include Section C (Training Session & Date) when cohort_training is true
- Include Section D (Handover Details) when company_equipment is true
- Exclude conditional sections when their flags are false

## Execution Checklist
1. Write Section A (Position/Start Date) using reference data:
   - Position: Project Analyst
   - Start Date: 2027-02-01

2. Write Section B (Contact Info) using reference data:
   - Contact Name: Alex Reed
   - Email: alex.reed@example.org

3. Write Section C (Training Session & Date) when cohort_training is true:
   - Training Session: TR-7317
   - Training Date: 2027-02-04

4. Write Section D (Handover Details) when company_equipment is true:
   - Handover Method: desk pickup
   - Handover Date: 2027-01-29

5. Call submit() after all required sections are written

## Cautions
- Verify all fields match the reference data exactly
- Do not include sections for false flags (support_requested, cross_city_move, normally_remote)
- Ensure no duplicate sections are added
- Confirm all required sections are present before submission

Current observations and environment feedback always override this skill.