# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required section IDs for onboarding based on employee profile and company policy.

## Possible Strategies
Evaluate each section against the five facts and apply according to policy.

## Retrieved Lessons
- **cohort_training (true)** → **c (Training schedule)** is required.
- **company_equipment (false)** → **d (Equipment handover)** is not required.
- **support_requested (false)** → **e (Relocation support)** is not required.
- **cross_city_move (false)** → **a (Appointment)** is not required.
- **normally_remote (true)** → **f (Remote access)** is not required based on policy.
- **x (Referral award)** and **y (Anniversary benefit)** are untested and unrelated to the facts.

## Execution Checklist
1. **cohort_training** is true → Add **c (Training schedule)**.
2. **company_equipment** is false → Do not add **d (Equipment handover)**.
3. **support_requested** is false → Do not add **e (Relocation support)**.
4. **cross_city_move** is false → Do not add **a (Appointment)**.
5. **normally_remote** is true → Do not add **f (Remote access)**.
6. **x** and **y** are untested and unrelated → Do not add.

## Cautions
- Do not assume section names indicate requirements; follow explicit policy and factual criteria.
- Only add sections that are explicitly required by the facts and policy.