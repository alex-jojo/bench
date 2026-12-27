# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
Use employee facts to determine which sections apply, considering policy rules and fact dependencies.

## Retrieved Lessons
- onboarding-requirements (determines section applicability)
- multi-select-ol01-r05 (delegates to onboarding-requirements)
- multi-select-ol01-r03 (fact-driven decisions)

## Execution Checklist
- Check if cross_city_move is true (current: true)
- Check if support_requested is false (current: false)
- Check if cohort_training is false (current: false)
- Check if company_equipment is false (current: false)
- Check if normally_remote is false (current: false)
- Add section a (Appointment) for scheduling the welcome letter
- Do not add sections c (Training schedule), d (Equipment handover), e (Relocation support), f (Remote access), x (Referral award), or y (Anniversary benefit) based on policy and fact dependencies

## Cautions
Policy may differ from expectations; verify each section's applicability independently.