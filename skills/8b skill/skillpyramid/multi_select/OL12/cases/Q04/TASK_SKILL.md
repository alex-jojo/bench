# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes and submit the completed draft.

## Possible Strategies
1. Use always-required-sections for foundational sections (Position/Start Date, Contact Information)
2. Include conditional sections based on attribute values:
   - Section C (Training) if cohort_training is true
   - Section G (Benefit Name) if company_equipment is true
3. Verify all fields match reference data
4. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- Always include mandatory sections from always-required-sections skill
- Conditional sections depend on attribute values:
  - cohort_training → Section C (Training Session/Date)
  - company_equipment → Section G (Benefit Name)
- Avoid duplicate sections and ensure field values match reference data exactly

## Execution Checklist
1. Write Section A (Position & Start Date) from reference data
2. Write Section B (Contact Information) from reference data
3. If cohort_training is true, write Section C with training_session and training_date
4. If company_equipment is true, write Section G with benefit_name
5. Verify all sections have correct fields matching reference data
6. Submit the draft when all required sections are included

## Cautions
- Do not include sections for false attributes (cross_city_move, support_requested, normally_remote)
- Ensure exact field values from reference data
- Avoid duplicate sections
- Submit only after verifying all required sections are present

Current observations and environment feedback always override this skill.