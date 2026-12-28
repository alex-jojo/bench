# Onboarding Sections for OL09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on company equipment and employee attributes.

## Possible Strategies
1. Check each section's dependency on the five facts.
2. Apply sections according to company policy and fact values.

## Retrieved Lessons
- **company_equipment** is true → **d (Equipment handover)** is required.
- **cross_city_move** is false → **b (Onboarding contact)** and **e (Relocation support)** are not required.
- **support_requested** is false → **e (Relocation support)** is not required.
- **normally_remote** is false → **f (Remote access)** is not required.
- **cohort_training** is false → **c (Training schedule)** is not required.

## Execution Checklist
- **d (Equipment handover)**: Required because company_equipment is true.
- **a (Appointment)**: Not required based on current facts (cross_city_move is false).
- **b (Onboarding contact)**: Not required (cross_city_move is false).
- **e (Relocation support)**: Not required (support_requested is false).
- **f (Remote access)**: Not required (normally_remote is false).
- **x (Referral award)**: Not required (no explicit fact links).
- **y (Anniversary benefit)**: Not required (no relevant fact links).

## Cautions
- Policy may differ from literal interpretations of section names; always verify against company rules.
- Ensure no extra or duplicate sections are added.