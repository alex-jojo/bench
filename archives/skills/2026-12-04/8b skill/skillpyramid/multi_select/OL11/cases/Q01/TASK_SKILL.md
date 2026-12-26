# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, then submit the completed document.

## Possible Strategies
1. Evaluate employee flags against section inclusion rules
2. Write required sections with correct field values from reference data
3. Submit the letter when all required sections are included

## Retrieved Lessons
- Sections a (Position/Start Date) and b (Contact Info) are always required (multi-select-ol11-r19)
- Sections c, d, e, f are conditional on specific flag combinations (multi-select-ol11-r19)
- Reference data contains values for all sections but only required sections should be included (multi-select-ol11-r09)
- All flags are currently false, so only mandatory sections should be written (multi-select-ol11-r08)

## Execution Checklist
1. Verify all flags are false: 
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Write required sections:
   - Section a (Position/Start Date):
     - Fields: position="Project Analyst", start_date="2027-01-11"
   - Section b (Contact Info):
     - Fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"

3. Confirm no conditional sections are required (cross_city_move/support_requested/normally_remote are all false)

4. Call submit() when all required sections are written

## Cautions
- Do not include sections for company equipment, training, relocation, or access slot as flags are all false
- Verify reference data fields match the exact strings in the work order
- Ensure no duplicate sections are written
- The benefit_name field exists in reference data but is not required in this case

Current observations and environment feedback always override this skill.