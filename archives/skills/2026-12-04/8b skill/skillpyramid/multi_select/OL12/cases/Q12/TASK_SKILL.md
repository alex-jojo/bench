# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes and reference data.

## Possible Strategies
1. Use always-required-sections skill for foundational sections (Position/Start Date, Contact Information)
2. Include conditional sections based on attribute combinations:
   - Section D (Handover Details) if cross_city_move and support_requested are true
   - Section C (Training) if cohort_training is true
   - Section F (Access Slot) if normally_remote is true
   - Section E (Relocation Support) if support_requested is true
   - Section G (Benefit Name) if company_equipment is true

## Retrieved Lessons
- Always include foundational sections via reused skill
- Conditional sections depend on attribute combinations (max 2 attributes)
- Verify field values match reference data exactly
- Avoid duplicate sections through strict attribute-based inclusion

## Execution Checklist
1. Write Section A (Position/Start Date) using always-required-sections skill
2. Write Section B (Contact Information) using always-required-sections skill
3. If cross_city_move is true and support_requested is true:
   - Write Section D with handover_method and handover_date
4. If cohort_training is true:
   - Write Section C with training_session and training_date
5. If normally_remote is true:
   - Write Section F with access_slot
6. If support_requested is true:
   - Write Section E with relocation_contact and relocation_deadline
7. If company_equipment is true:
   - Write Section G with benefit_name
8. Submit the completed letter when all required sections are included

## Cautions
- Verify attribute combinations match section requirements
- Ensure all fields use exact reference data values
- Avoid writing sections for false attributes
- Do not submit until all required sections are correctly included
- Watch for duplicate sections that could cause failure

Current observations and environment feedback always override this skill.