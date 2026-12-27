# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee facts and company policy.

## Possible Strategies
1. Check each catalog entry against the provided employee facts and policy guidelines.
2. Apply sections based on explicit fact dependencies and policy rules.

## Retrieved Lessons
- **onboarding-requirements**: Sections a, c, d, f are required based on employee facts.
- **multi-select-ol01-r03**: Delegates to onboarding-requirements for fact-driven decisions.
- **multi-select-ol01-r05**: Uses onboarding-requirements to determine sections based on facts.

## Execution Checklist
- **a (Appointment)**: Required for scheduling the welcome letter (policy rule, not fact-dependent).
- **c (Training schedule)**: Excluded because cohort_training is false.
- **d (Equipment handover)**: Excluded because company_equipment is false.
- **f (Remote access)**: Excluded because normally_remote is false.
- **e (Relocation support)**: Excluded because cross_city_move is false despite support_requested being true.
- **b (Onboarding contact)**: Excluded as no fact links it.
- **x (Referral award)** and **y (Anniversary benefit)**: Excluded as not required by facts.

## Cautions
- Do not assume section requirements based on names; follow policy guidelines and fact dependencies.
- Ensure no untested or unsupported sections are included.
- Verify that all sections match the employee's facts and policy requirements.