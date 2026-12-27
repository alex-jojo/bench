# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee facts and company policy.

## Possible Strategies
1. Check each fact (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against catalog entries.
2. Apply sections based on company policy, not direct correlations between option names and requirements.
3. Use the onboarding-requirements skill to validate section selections.

## Retrieved Lessons
- **onboarding-requirements**: Maps facts to sections (a, c, d, f) based on policy.
- **multi-select-ol01-r05**: Delegates to onboarding-requirements for fact-driven decisions.
- **multi-select-ol01-r03**: Ensures sections are only added when facts explicitly trigger inclusion.

## Execution Checklist
- **cohort_training**: True → Add **c (Training schedule)**.
- **company_equipment**: True → Add **d (Equipment handover)**.
- **cross_city_move**: False → Exclude **e (Relocation support)**.
- **support_requested**: False → Exclude **e (Relocation support)**.
- **normally_remote**: False → Exclude **f (Remote access)**.

**Final Sections**: a (Appointment), c (Training schedule), d (Equipment handover).

## Cautions
- Policy may override name-based assumptions; verify section applicability against company rules.
- Do not include sections for untested possibilities (e.g., b, x, y).
- Ensure exactly the required sections are added, no duplicates or omissions.