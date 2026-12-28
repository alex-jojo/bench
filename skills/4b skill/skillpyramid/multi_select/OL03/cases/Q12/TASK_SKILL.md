# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. Check each fact and apply catalog section criteria from retrieved skills.
2. Use the five facts in the work order to determine which sections are required.
3. Follow the policy that sections depend on facts, not just names.

## Retrieved Lessons
- **b (Onboarding contact)**: Required for new hires (confirmed by the employee’s start date and new status).
- **d (Equipment handover)**: Required because company_equipment is true.
- **e (Relocation support)**: Required because cross_city_move is true and support_requested is true.
- **c (Training schedule)**: Required because cohort_training is true.
- **f (Remote access)**: Required because normally_remote is true.

## Execution Checklist
- **cohort_training** is true → **c** (Training schedule) is required.
- **company_equipment** is true → **d** (Equipment handover) is required.
- **cross_city_move** is true and **support_requested** is true → **e** (Relocation support) is required.
- **normally_remote** is true → **f** (Remote access) is required.
- **Onboarding contact** (b) is required for new hires.

## Cautions
- Policy requires evidence-based selection, not name-based assumptions.
- Ensure each section is checked against the facts, not just the section name.
- Avoid including sections not directly supported by the facts.