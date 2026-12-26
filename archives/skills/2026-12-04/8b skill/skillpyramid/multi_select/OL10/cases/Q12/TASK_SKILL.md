# Onboarding Letter Generation for OL10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and submit the completed draft.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Write sections with correct field values from reference data
3. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- **Section a (Position & Start Date):** Always required (confirmed in R13, R16, R03)
- **Section b (Contact Info):** Always required (confirmed in R13, R16, R03)
- **Section d (Handover Details):** Required if `cross_city_move` is true (confirmed in R13, R16)
- **Section e (Relocation Support):** Required if `support_requested` is true (confirmed in R13, R03)
- **Section f (Access Slot):** Required if `normally_remote` is true (confirmed in R05, R10)
- **Section c (Training):** Required if `cohort_training` is true (confirmed in R13, R16)

## Execution Checklist
1. **Check attributes:** 
   - `cohort_training`: true → include section c
   - `company_equipment`: true → no specific section requirement
   - `cross_city_move`: true → include sections d and e
   - `support_requested`: true → include section e
   - `normally_remote`: true → include section f

2. **Write sections with correct fields:**
   - Section a: position="Project Analyst", start_date="2027-03-29"
   - Section b: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section c: training_session="TR-6964", training_date="2027-03-30"
   - Section d: handover_method="courier delivery", handover_date="2027-03-29"
   - Section e: relocation_contact="Jo Vale", relocation_deadline="2027-04-05"
   - Section f: access_slot="2027-03-29 14:00 UTC"

3. **Submit the draft** after all required sections are written

## Cautions
- Ensure all field values match the reference data exactly
- Verify section inclusion rules for attribute combinations (e.g., `cohort_training` and `support_requested` interactions)
- Reserve one call for submission
Current observations and environment feedback always override this skill.