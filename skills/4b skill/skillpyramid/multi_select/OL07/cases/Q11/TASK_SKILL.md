# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and catalog policies.

## Possible Strategies
1. Map employee attributes to section dependencies.
2. Validate section applicability against policy.
3. Compile required sections based on the employee's profile.

## Retrieved Lessons
- **Section a (Appointment)** is required for onboarding a new hire, regardless of other factors.
- **Section d (Equipment handover)** is required because the employee will receive company equipment.
- **Section f (Remote access)** is required because the employee usually works remotely.

## Execution Checklist
- **cohort_training is false** → **c (Training schedule)** is not required.
- **company_equipment is true** → **d (Equipment handover)** is required.
- **cross_city_move is true** but **support_requested is false** → **e (Relocation support)** is not required.
- **normally_remote is true** → **f (Remote access)** is required.
- **a (Appointment)** is required for onboarding, as the employee is new and needs a welcome letter.

## Cautions
- Policy may differ from attribute names; verify section applicability directly against catalog rules.
- **b (Onboarding contact)** is not required based on the provided facts.
- **x (Referral award)** and **y (Anniversary benefit)** are not required as there is no evidence linking them to the facts.