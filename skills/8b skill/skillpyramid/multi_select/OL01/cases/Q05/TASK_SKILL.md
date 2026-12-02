# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes like remote work status and training requirements.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Extract field values from reference data
3. Write sections using the write_section tool
4. Submit the completed draft

## Retrieved Lessons
- Use mandatory sections "a" and "b" for position/start date and contact details
- Include Section "c" (Training Details) when cohort_training is true
- Include Section "f" (Access Slot) when normally_remote is true
- Avoid duplicate sections and ensure field values match reference data exactly

## Execution Checklist
1. Write Section "a" (Position & Start Date) with:
   - position: "Design Assistant"
   - start_date: "2027-02-08"

2. Write Section "b" (Contact Information) with:
   - contact_name: "Casey Moss"
   - contact_email: "casey.moss@example.org"

3. Write Section "c" (Training Details) with:
   - training_session: "TR-4803"
   - training_date: "2027-02-09"

4. Write Section "f" (Remote Access) with:
   - access_slot: "2027-02-08 11:00 UTC"
   - benefit_name: "book voucher"

5. Submit the draft after all required sections are written

## Cautions
- Verify all fields match reference data exactly
- Do not add sections for attributes that are false
- Ensure no duplicate sections are written
- Submit only after all required sections are included

Current observations and environment feedback always override this skill.