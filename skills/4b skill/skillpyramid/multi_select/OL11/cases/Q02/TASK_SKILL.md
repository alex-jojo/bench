# Select Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Check if the employee is in cohort training (cohort_training: true) and include training schedule (c).
2. Include onboarding contact (b) as a standard onboarding step.
3. Include appointment (a) for scheduling the welcome letter.
4. Exclude sections not explicitly required by the facts or policy.

## Retrieved Lessons
- **Training schedule (c)** is required when the employee is in cohort training, despite the policy not explicitly linking it to cohort status.
- **Onboarding contact (b)** is a standard requirement for new hires.
- **Appointment (a)** is necessary for scheduling the welcome letter.

## Execution Checklist
- **cohort_training** is true → include **c (Training schedule)**.
- **cross_city_move** is false and **support_requested** is false → exclude **e (Relocation support)**.
- **company_equipment** is false → exclude **d (Equipment handover)**.
- **normally_remote** is false → exclude **f (Remote access)**.
- **Anniversary benefit (y)** and **Referral award (x)** are not required by the facts.

## Cautions
- Avoid including sections not explicitly supported by the facts or policy.
- The inclusion of **c (Training schedule)** is based on the employee's cohort training status, even though the policy does not explicitly tie it to this fact.
- Always verify against the current facts and policy rules before adding sections.