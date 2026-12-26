# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and writing them with correct field values from the reference data.

## Possible Strategies
1. Reuse always-required sections (a and b) from foundational skill
2. Add conditional sections based on true attributes: 
   - Section "c" (Training Details) when cohort_training is true
   - Section "d" (Handover Details) when company_equipment is true
   - Section "e" (Benefit Details) when company_equipment is true

## Retrieved Lessons
- Always-required sections (a and b) must be included via reuse
- Section "c" requires training_session and training_date when cohort_training is true
- Section "d" requires handover_method and handover_date when company_equipment is true
- Section "e" requires benefit_name and referral_code when company_equipment is true

## Execution Checklist
1. [write_section] Section "a" with position and start_date from reference data
2. [write_section] Section "b" with contact_name and contact_email from reference data
3. [write_section] Section "c" with training_session and training_date (only if cohort_training is true)
4. [write_section] Section "d" with handover_method and handover_date (only if company_equipment is true)
5. [write_section] Section "e" with benefit_name and referral_code (only if company_equipment is true)
6. [submit] Finalize letter after all required sections are written

## Cautions
- Verify all sections match reference data exactly
- Do not include sections for false attributes
- Ensure no duplicate sections are written
- Fields must match reference data precisely
- Submit only after all required sections are correctly written

Current observations and environment feedback always override this skill.