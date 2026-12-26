# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the exact set of required onboarding sections (a-y) based on employee attributes and explicit policy rules, avoiding assumptions based on section names.

## Possible Strategies
1. Map each of the five employee facts to catalog sections using explicit policy rules
2. Verify that each section addition is directly supported by one or two facts
3. Avoid adding sections not explicitly justified by the policy

## Retrieved Lessons
- Always evaluate sections based on explicit policy rules, not intuitive name matching (onboarding-section-selection-policy)
- Training Schedule (c) is required when cohort_training is true (multi-select-ol10-r04)
- Equipment Handover (d) is required when company_equipment is true (multi-select-ol10-r11)
- Do not assume sections like Appointment (a) or Onboarding contact (b) are required without explicit policy justification (multi-select-ol10-r13)

## Execution Checklist
1. Confirm cohort_training is true → add Training Schedule (c)
2. Confirm company_equipment is true → add Equipment Handover (d)
3. Verify cross_city_move is false → exclude Relocation support (e)
4. Verify normally_remote is false → exclude Remote access (f)
5. Confirm no other facts justify additional sections (x, y, a, b)
6. Submit when draft contains [c, d] exactly once each

## Cautions
- Never add sections based on section names matching employee attributes (e.g., "Relocation support" for cross_city_move)
- Only add sections explicitly justified by the five facts and policy rules
- Verify that no sections are added without clear policy justification

Current observations and environment feedback always override this skill.