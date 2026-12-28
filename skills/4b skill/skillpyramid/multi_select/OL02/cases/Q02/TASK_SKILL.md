# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's applicability using the five provided facts and company policy. Prioritize sections directly tied to cohort training and onboarding process.

## Retrieved Lessons
- Use cohort_training to determine training schedule (c)
- Use onboarding-related facts to select appointment (a) and onboarding contact (b)
- Avoid sections not triggered by employee attributes (e, f, x, y)

## Execution Checklist
- **cohort_training** is true → include **c (Training schedule)**
- **onboarding** requires **a (Appointment)** and **b (Onboarding contact)**
- **cross_city_move** is false → exclude **e (Relocation support)**
- **normally_remote** is false → exclude **f (Remote access)**
- **company_equipment** is false → exclude **d (Equipment handover)**
- **support_requested** is false → exclude **e (Relocation support)**
- **referral award** (x) and **anniversary benefit** (y) are untested → exclude

## Cautions
Do not assume section applicability based on names; strictly follow policy and facts. Always verify against the five facts and company policy.