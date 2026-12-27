# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes like cross-city move, support requested, and remote work status.

## Possible Strategies
- Check each section's policy requirements against the employee's facts.
- Prioritize sections related to relocation and remote work status.

## Retrieved Lessons
- **onboarding-requirements**: Sections a (Appointment), c (Training schedule), d (Equipment handover), and f (Remote access) are required based on specific facts.
- **multi-select-ol01-r05**: Delegates to onboarding-requirements for fact-driven decisions.
- **multi-select-ol01-r03**: Ensures sections are added only when facts explicitly trigger inclusion.

## Execution Checklist
- **a (Appointment)**: Required for scheduling the welcome letter (even without a start date, as the employee is moving).
- **c (Training schedule)**: Not required since cohort_training is false.
- **d (Equipment handover)**: Not required since company_equipment is false.
- **e (Relocation support)**: Required because cross_city_move is true and support_requested is true.
- **f (Remote access)**: Not required since normally_remote is false.

## Cautions
- Avoid assuming section requirements based solely on option names; verify against policy and facts.
- Ensure no sections are added without direct fact-based justification.
- Cross-check all decisions with the provided facts and policy.