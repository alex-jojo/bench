# Onboarding Sections for Cohort Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts, prioritizing cohort training status and company policy.

## Possible Strategies
1. Check cohort_training status to determine Training schedule (c) requirement.
2. Apply company policy for equipment handover (d) if company_equipment is true.
3. Verify cross_city_move and support_requested to determine Relocation support (e) applicability.
4. Use normally_remote to decide Remote access (f) need.
5. Confirm Appointment (a) for onboarding processes.

## Retrieved Lessons
- **cohort_training (true)** → **c (Training schedule)** is required.
- **company_equipment (false)** → **d (Equipment handover)** is not required.
- **support_requested (false)** → **e (Relocation support)** is not required.
- **normally_remote (false)** → **f (Remote access)** is not required.
- **cross_city_move (false)** → **b (Onboarding contact)** is not required.

## Execution Checklist
- **cohort_training** is true → Add **c (Training schedule)**.
- **company_equipment** is false → Skip **d (Equipment handover)**.
- **support_requested** is false → Skip **e (Relocation support)**.
- **normally_remote** is false → Skip **f (Remote access)**.
- **cross_city_move** is false → Skip **b (Onboarding contact)**.
- **Appointment (a)** is required for onboarding processes → Add **a (Appointment)**.

## Cautions
- Policy may differ from literal interpretations of section names; verify against company-specific rules.
- Ensure no extraneous sections are added (e.g., x, y) without clear policy linkage.
- Submit only when all required sections are included exactly once.