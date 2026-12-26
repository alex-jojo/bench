# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter containing mandatory foundational sections and conditional sections based on employee attributes like cohort training and remote work status.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Add conditional sections for cohort training and remote work status
3. Verify section inclusion logic against employee attributes
4. Submit the final draft when all required sections are correctly written

## Retrieved Lessons
- Use position-start-date-contact-info skill for mandatory sections A and B
- Include Section C (Training Session & Date) when cohort_training is true
- Include Section F (Access Slot) when normally_remote is true
- Ensure no duplicate sections in the final draft
- Verify all fields match work_order.reference values

## Execution Checklist
1. Reuse position-start-date-contact-info skill to write sections A and B:
   - Section A: Position "Design Assistant", Start Date "2027-02-08"
   - Section B: Contact Name "Casey Moss", Email "casey.moss@example.org"

2. Write Section C (Training Session & Date) because cohort_training is true:
   - Training Session: "TR-4803"
   - Training Date: "2027-02-09"

3. Write Section F (Access Slot) because normally_remote is true:
   - Access Slot: "2027-02-08 11:00 UTC"

4. Verify no duplicate sections exist in the draft

5. Call submit() exactly once after all required sections are correctly written

## Cautions
- Ensure section IDs match reference fields exactly
- Do not include sections when their conditions are not met
- Verify all field values come directly from work_order.reference
- Reserve one call to submit() for the final step
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.