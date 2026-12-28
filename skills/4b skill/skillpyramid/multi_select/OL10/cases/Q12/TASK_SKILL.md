# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Map each employee attribute to applicable sections using policy rules.
2. Check for dependencies between facts and section requirements.
3. Validate against policy guidelines to ensure sections are included or excluded correctly.

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true and `cross_city_move` is true.
- **Remote access (f)** is required when `normally_remote` is true.
- **Training schedule (c)** is required when `cohort_training` is true.
- **Equipment handover (d)** is required when `company_equipment` is true.
- **Appointment (a)** is required for onboarding processes.

## Execution Checklist
- **cohort_training** is true → include **c (Training schedule)**.
- **company_equipment** is true → include **d (Equipment handover)**.
- **cross_city_move** is true and **support_requested** is true → include **e (Relocation support)**.
- **normally_remote** is true → include **f (Remote access)**.
- **Appointment (a)** is required for onboarding → include **a (Appointment)**.

## Cautions
- Policy may differ from surface-level expectations; avoid assumptions about option names indicating requirements.
- Ensure all sections are validated against the company's fixed policy and fact dependencies.
- Do not include sections without explicit policy support or fact alignment.