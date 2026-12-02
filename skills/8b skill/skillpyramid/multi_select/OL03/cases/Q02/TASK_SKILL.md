# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, using reusable components for foundational information and conditional sections for specific needs.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Add conditional sections based on attribute flags (cohort_training, company_equipment, etc.)
3. Ensure all fields are sourced from the reference data
4. Submit the completed letter with exactly one copy of each required section

## Retrieved Lessons
- Use the position-start-date-contact-info skill for mandatory sections A and B
- Add Section C (Training Session & Date) when cohort_training is true
- Include conditional sections only when their corresponding flags are true
- Verify no duplicate sections exist in the final draft

## Execution Checklist
1. Reuse position-start-date-contact-info skill to include sections A and B with:
   - Position: Office Coordinator
   - Start Date: 2027-01-18
   - Contact Name: Casey Moss
   - Contact Email: casey.moss@example.org

2. Since cohort_training is true, write Section C with:
   - Training Session: TR-9687
   - Training Date: 2027-01-20

3. Verify no other conditional sections (D, E, F, G) are needed as their flags are false

4. Call submit() when all required sections are correctly included

## Cautions
- Do not include sections for company_equipment, support_requested, or cross_city_move as these flags are false
- Ensure no duplicate sections are added
- Confirm all field values come directly from the reference data
- Reserve one call to submit() for the final step

Current observations and environment feedback always override this skill.