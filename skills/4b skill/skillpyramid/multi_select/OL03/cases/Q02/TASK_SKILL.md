# Onboarding Letter Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required section IDs for an onboarding letter based on employee profile facts and company policy.

## Possible Strategies
- Check each catalog entry against the five facts in the work order
- Apply company policy that sections may depend on one or two facts
- Use retrieved skills as contextual guidance

## Retrieved Lessons
- Sections a (Appointment), b (Onboarding contact), e (Relocation support), and y (Anniversary benefit) are relevant when cohort training is true
- Sections b (Onboarding contact), d (Equipment handover), and e (Relocation support) are required when specific flags are true

## Execution Checklist
- If cohort_training is true: add section c (Training schedule)
- If onboarding contact is required: add section b (Onboarding contact)
- If company_equipment is false: do not add section d (Equipment handover)
- If support_requested is false: do not add section e (Relocation support)
- If normally_remote is false: do not add section f (Remote access)

## Cautions
- Do not assume section requirements based on option names
- Verify each section's applicability against the five facts
- Ensure no duplicate or missing sections when submitting