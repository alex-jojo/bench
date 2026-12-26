# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by determining which sections to include based on employee attributes and writing them with correct field values from the reference data.

## Possible Strategies
1. Evaluate attribute combinations against section inclusion rules
2. Write required sections using reference data
3. Submit the completed letter

## Retrieved Lessons
- **Always Required Sections**: 
  - Section A (Position & Start Date) and B (Contact Details) are always included
  - Section F (Access Slot) is required when normally_remote is true
- **Conditional Sections**: 
  - Section C (Training) if cohort_training is true
  - Section D (Handover) if company_equipment is true
  - Section E (Relocation) if support_requested is true (and cross_city_move is true)

## Execution Checklist
1. **Write Section A** with position and start_date from reference data
2. **Write Section B** with contact_name and contact_email from reference data
3. **Write Section C** with training_session and training_date from reference data
4. **Write Section D** with handover_method and handover_date from reference data
5. **Write Section E** with relocation_contact and relocation_deadline from reference data
6. **Write Section F** with access_slot from reference data
7. **Submit** the draft when all required sections are written

## Cautions
- Ensure sections are included exactly once
- Verify all field values match reference data
- Do not include sections not triggered by attribute combinations
- Submit only after all required sections are correctly written

Current observations and environment feedback always override this skill.