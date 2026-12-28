# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile and company guidelines.

## Possible Strategies
1. Evaluate company_equipment status.
2. Check cross_city_move flag.
3. Assess support_requested and normally_remote status.
4. Determine cohort_training requirement.

## Retrieved Lessons
- **multi-select-ol07-r16**: Required sections include a, b, c, d.
- **multi-select-ol07-r11**: Focus on company equipment and onboarding processes.
- **multi-select-ol07-r07**: Training schedule (c) is required if cohort_training is true, but it is false here.
- **multi-select-ol07-r12**: Relocation support (e) is required if support_requested is true, but it is false here.

## Execution Checklist
- **company_equipment is true** → **d (Equipment handover)** is required.
- **cohort_training is false** → **c (Training schedule)** is not required.
- **support_requested is false** → **e (Relocation support)** is not required.
- **normally_remote is false** → **f (Remote access)** is not required.
- **cross_city_move is false** → **e (Relocation support)** is not required.
- **Appointment (a)** is included in the trajectory but not explicitly mandated by the facts.

## Cautions
- Policy may differ from literal attribute interpretations; verify against catalog entries.
- **Appointment (a)** may be required for onboarding, but its inclusion is not strictly dictated by the facts.
- **Referral award (x)** and **Anniversary benefit (y)** are not required based on the given facts.