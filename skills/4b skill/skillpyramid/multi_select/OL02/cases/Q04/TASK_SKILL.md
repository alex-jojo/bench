# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on provided facts (cohort_training, company_equipment, etc.) and apply according to policy.

## Retrieved Lessons
- **Section "a" (Appointment)** is required for preparing a welcome letter for a new employee.
- **Section "b" (Onboarding contact)** is required for onboarding processes.
- **Section "c" (Training schedule)** is required for cohort training.
- **Section "d" (Equipment handover)** is required for company equipment issuance.
- **Sections "e", "f", "x", "y"** are untested and not required based on current facts.

## Execution Checklist
- **Check "a"**: Required for onboarding letter preparation.
- **Check "b"**: Required for onboarding contact.
- **Check "c"**: Required due to cohort_training = true.
- **Check "d"**: Required due to company_equipment = true.
- **Check "e"**: Not required as cross_city_move = false and support_requested = false.
- **Check "f"**: Not required as normally_remote = false.
- **Check "x" and "y"**: Not required as no evidence links them to current facts.

## Cautions
- Do not assume section requirements based on names; strictly follow policy and facts.
- Untested possibilities (e.g., relocation support) should be excluded unless explicitly supported.
- Ensure no duplicates or missing sections in the final draft.