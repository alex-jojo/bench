# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes, populating fields from reference data, and submitting the completed letter.

## Possible Strategies
1. Analyze employee attributes (cohort_training, normally_remote) to determine required sections
2. Extract field values from reference data for each required section
3. Execute write_section calls for all required sections
4. Submit the final document after verifying all sections are correctly included

## Retrieved Lessons
- **Section A (Position & Start Date):** Always required (reference: multi-select-ol07-r06, multi-select-ol07-r01)
- **Section B (Contact Details):** Required when normally_remote is true (reference: multi-select-ol07-r06, multi-select-ol07-r03)
- **Section C (Training):** Required when cohort_training is true (reference: onboarding-letter-section-policy, multi-select-ol07-r01)
- **Section F (Access Slot):** Required when normally_remote is true (reference: multi-select-ol07-r06, multi-select-ol07-r03)

## Execution Checklist
1. **Verify attributes:** Confirm cohort_training=true and normally_remote=true
2. **Write Section A:** 
   - Fields: position="Design Assistant", start_date="2027-02-08"
3. **Write Section B:** 
   - Fields: contact_name="Casey Moss", contact_email="casey.moss@example.org"
4. **Write Section C:** 
   - Fields: training_session="TR-4803", training_date="2027-02-09"
5. **Write Section F:** 
   - Fields: access_slot="2027-02-08 11:00 UTC"
6. **Submit:** Call submit() after all required sections are written

## Cautions
- Ensure no duplicate sections are written
- Verify all fields match the reference data exactly
- Do not include sections for company_equipment or relocation support (attributes are false)
- Reserve one call for submit() after all sections are written

Current observations and environment feedback always override this skill.