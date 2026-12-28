# Onboarding Sections for OL09 Work Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on provided facts and reference material to determine applicability.

## Retrieved Lessons
- **cohort_training (true)** → **c (Training schedule)** is required.
- **cross_city_move (true)** and **support_requested (true)** → **e (Relocation support)** is required.
- **onboarding contact (b)** is required for a welcome letter due to cross-city move.
- **Appointment (a)** is required for onboarding coordination.

## Execution Checklist
- **add_section("a")**: Required for onboarding coordination due to cross-city move.
- **add_section("b")**: Required for onboarding contact as the employee is new.
- **add_section("c")**: Required for cohort training.
- **add_section("e")**: Required for relocation support due to cross-city move and support request.

## Cautions
- **company_equipment (false)** → **d (Equipment handover)** is not required.
- **normally_remote (false)** → **f (Remote access)** is not required.
- **x (Referral award)** and **y (Anniversary benefit)** are not required based on facts.
- Policy may override literal attribute interpretations; verify each section's dependency independently.