# Onboarding Sections Selection for OL08 Work Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Evaluate the five key employee attributes: company_equipment, cross_city_move, normally_remote, support_requested, and cohort_training.
2. Match these attributes to the catalog of sections (a-x) using the provided policy and retrieved lessons.
3. Apply the company's fixed policy to determine which sections are required, untested, or excluded.

## Retrieved Lessons
- **multi-select-ol08-r10**: Relocation support (e) is required if support_requested is true, but excluded here as it is false.
- **multi-select-ol08-r05**: Onboarding contact (b) and equipment handover (d) are universally required for onboarding.
- **multi-select-ol08-r10**: Appointment (a) is required for onboarding processes regardless of specific facts.
- **multi-select-ol08-r04**: Equipment handover (d) is required when company_equipment is true.

## Execution Checklist
- **company_equipment** is true → **d (Equipment handover)** is required.
- **cross_city_move** is true → **e (Relocation support)** is excluded (support_requested is false).
- **normally_remote** is true → **f (Remote access)** is not required.
- **cohort_training** is false → **c (Training schedule)** is not required.
- **support_requested** is false → **e (Relocation support)** is excluded.
- **Appointment (a)** and **Onboarding contact (b)** are universally required for onboarding.

## Cautions
- Policy overrides nominal expectations; verify section requirements against facts, not just attribute names.
- Sections like **x (Referral award)** and **y (Anniversary benefit)** are untested and should be excluded.
- **Training schedule (c)** may apply to non-cohort training scenarios but is not required here.
- **Remote access (f)** is not required when normally_remote is true.

Current observations and environment feedback always override this skill.