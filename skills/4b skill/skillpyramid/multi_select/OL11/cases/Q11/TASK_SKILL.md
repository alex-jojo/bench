# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
1. Check each catalog entry against the five facts
2. Apply policy rules for section requirements
3. Verify dependencies between facts and sections

## Retrieved Lessons
- Sections a (Appointment), b (Onboarding contact), and c (Training schedule) are required for cross-city moves and remote work
- Equipment handover (d) is required when company_equipment is true
- Remote access (f) is required when normally_remote is true
- Relocation support (e) is not required when support_requested is false

## Execution Checklist
- [ ] Check company_equipment: true → add d (Equipment handover)
- [ ] Check cross_city_move: true → add b (Onboarding contact)
- [ ] Check normally_remote: true → add f (Remote access)
- [ ] Check cohort_training: false → do not add c (Training schedule)
- [ ] Check support_requested: false → exclude e (Relocation support)

## Cautions
- Do not assume section requirements based on option names
- Verify section dependencies with company policy
- Only add sections that match the current profile facts
- Submit when all required sections are added exactly once