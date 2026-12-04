# Onboarding Letter Section Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by implementing the company's section inclusion policy based on work order attributes

## Possible Strategies
1. Use the inclusion policy to determine required sections based on work order flags
2. Validate section fields against reference data
3. Append sections in any order using write_section
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact info) regardless of attributes
- Include section c (training details) when cohort_training is true
- Include section f (access slot) when normally_remote is true
- Exclude sections d (handover) when company_equipment is false
- Exclude section e (relocation) when both cross_city_move and support_requested are false

## Execution Checklist
1. Confirm sections a and b are always included with:
   - position: Design Assistant
   - start_date: 2027-02-08
   - contact_name: Casey Moss
   - contact_email: casey.moss@example.org

2. Include section c (training details) since cohort_training is true:
   - training_session: TR-4803
   - training_date: 2027-02-09

3. Include section f (access slot) since normally_remote is true:
   - access_slot: 2027-02-08 11:00 UTC

4. Exclude sections d and e as their conditions are not met

5. Call write_section for each required section with exact field values from reference data

6. Call submit() when all required sections are correctly included

## Cautions
- Once a section is written with errors, it cannot be corrected - must ensure initial selection accuracy
- Verify field values exactly match reference data
- Do not include sections not triggered by attribute conditions
- Ensure no duplicate sections are added

Current observations and environment feedback always override this skill.