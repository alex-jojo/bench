# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by determining required sections based on employee attributes and populating fields from reference data.

## Possible Strategies
1. Analyze employee attributes to determine required sections
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter

## Retrieved Lessons
- Use attribute-based section selection from onboarding-letter-section-inclusion-rules
- Always include sections a (position & start date) and b (contact name & email)
- Conditionally include sections based on:
  - d (handover) when company_equipment is true
  - e (relocation) when support_requested is true or cross_city_move is true
  - f (access slot) when normally_remote is true

## Execution Checklist
- Verify company_equipment is true → write section d with handover_method and handover_date
- Verify cross_city_move is true and support_requested is false → write section e with relocation_contact and relocation_deadline
- Verify normally_remote is true → write section f with access_slot
- Always write sections a and b with position/start_date and contact details
- Confirm all fields match reference data exactly
- Reserve final call for submit()

## Cautions
- Do not include sections based on more than two attributes
- Avoid duplicate sections (e.g., writing section a twice)
- Field value mismatches invalidate the letter
- The submit() call must be the final action

Current observations and environment feedback always override this skill.