# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter with conditionally required sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Write required sections using write_section tool with reference data
3. Submit when all required sections are correctly written

## Retrieved Lessons
- Use mandatory sections from always-required-sections skill (Position/Start Date, Contact Info)
- Include Section C (Training) when cohort_training is true
- Include Section D (Handover) when cross_city_move and support_requested are true
- Include Section E (Relocation Support) when support_requested is true

## Execution Checklist
- Check if cohort_training is true → write Section C with training_session and training_date
- Check if cross_city_move and support_requested are true → write Section D with handover_method and handover_date
- Check if support_requested is true → write Section E with relocation_contact and relocation_deadline
- Verify all sections have correct fields from reference data
- Ensure no duplicate sections
- Call submit when all required sections are written

## Cautions
- Ensure attribute evaluations align with policy constraints (max 2 attributes per section)
- Avoid extra/duplicate sections
- Verify all fields match reference data exactly
- Reserve one call to submit after completing all sections

Current observations and environment feedback always override this skill.