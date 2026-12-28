# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each fact against the catalog entries to determine applicability.
2. Use the retrieved skills to validate dependencies and policy rules.
3. Ensure sections are added only if they align with the provided facts.

## Retrieved Lessons
- **Training schedule (c):** Required when cohort_training is true (employee attends training).
- **Remote access (f):** Required when normally_remote is true (employee works remotely).
- **Appointment (a):** Necessary for scheduling the welcome letter for the employee's start date.

## Execution Checklist
- **cohort_training = true** → Add **c** (Training schedule).
- **normally_remote = true** → Add **f** (Remote access).
- **Appointment (a):** Add for the welcome letter, even if not explicitly mandated by facts.
- **Equipment handover (d):** Not required when company_equipment = false.
- **Relocation support (e):** Not required when support_requested = false.
- **Referral award (x) and Anniversary benefit (y):** Not supported by facts.

## Cautions
- Policy may override names; verify each section's dependency on facts.
- Avoid adding sections not explicitly tied to the provided facts.
- Ensure no duplicates or extra sections are added.