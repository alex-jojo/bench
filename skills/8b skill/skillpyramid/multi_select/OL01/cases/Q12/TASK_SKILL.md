# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete onboarding letter with required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Use attribute-based conditional logic to select required sections
2. Reuse mandatory sections for position/start date and contact details
3. Add conditional sections based on attribute combinations
4. Write sections using write_section tool with exact field values
5. Submit the letter when all required sections are correctly written

## Retrieved Lessons
- Use onboarding-section-inclusion-rules for attribute-based section selection
- Reuse position-start-date-contact-details for mandatory sections "a" and "b"
- Include Section "c" (Training) when cohort_training is true
- Include Section "d" (Handover) when company_equipment is true
- Include Section "e" (Relocation) when cross_city_move or support_requested is true
- Include Section "f" (Access Slot) when normally_remote is true
- Include Section "x" (Referral Code) when support_requested is true

## Execution Checklist
1. Verify mandatory sections "a" and "b" are included via reuse of position-start-date-contact-details
2. Check if cohort_training is true → write Section "c" with training_session and training_date
3. Check if company_equipment is true → write Section "d" with handover_method and handover_date
4. Check if cross_city_move or support_requested is true → write Section "e" with relocation_contact and relocation_deadline
5. Check if normally_remote is true → write Section "f" with access_slot and benefit_name
6. Check if support_requested is true → write Section "x" with referral_code
7. Confirm no duplicate sections are written
8. Ensure all fields match reference data exactly
9. Call submit() when all required sections are correctly written

## Cautions
- Always verify field values match reference data exactly
- Avoid writing sections not required by attribute combinations
- Be cautious of duplicate section entries
- Do not modify mandatory sections logic - must use delegated skill
- Ensure all sections are required by at most two attributes as per policy
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.