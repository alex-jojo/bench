# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check the `cohort_training` status to determine if the training schedule (c) is required.
2. Evaluate `company_equipment`, `cross_city_move`, and `support_requested` for relocation-related sections.
3. Assess `normally_remote` for remote access requirements.

## Retrieved Lessons
- **Training schedule (c):** Required when `cohort_training` is true, as per policy.
- **Appointment (a):** Required for the welcome letter preparation, inferred from the task context.
- **Equipment handover (d):** Not required when `company_equipment` is false.
- **Relocation support (e):** Not required when `support_requested` is false.
- **Remote access (f):** Not required when `normally_remote` is false.

## Execution Checklist
- **cohort_training** is true → add **c** (Training schedule).
- **company_equipment** is false → do not add **d** (Equipment handover).
- **support_requested** is false → do not add **e** (Relocation support).
- **normally_remote** is false → do not add **f** (Remote access).
- **Appointment (a)** is required for the welcome letter → add **a**.

## Cautions
- Policy may differ from expectations; do not assume sections are required based solely on names.
- Cross-check all facts against the catalog entries and policy guidelines.
- The initial observation's trajectory included sections not strictly required by the facts, indicating potential policy ambiguities.