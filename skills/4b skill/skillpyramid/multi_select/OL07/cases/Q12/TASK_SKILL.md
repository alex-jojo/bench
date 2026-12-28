# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on the employee's profile facts.

## Possible Strategies
1. Check each section's applicability based on the provided facts.
2. Apply sections that depend on the given facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
3. Ensure each required section is added exactly once.

## Retrieved Lessons
- The required sections include a (Appointment), b (Onboarding contact), c (Training schedule), d (Equipment handover), e (Relocation support), and f (Remote access) based on the employee's profile.

## Execution Checklist
- **cohort_training** is true → add section **c** (Training schedule).
- **company_equipment** is true → add section **d** (Equipment handover).
- **cross_city_move** is true and **support_requested** is true → add section **e** (Relocation support).
- **normally_remote** is true → add section **f** (Remote access).
- **Onboarding contact** (b) is always required for onboarding processes → add section **b** (Onboarding contact).
- **Appointment** (a) is required for scheduling onboarding activities → add section **a** (Appointment).

## Cautions
- Only add sections that are explicitly required by the facts and company policy.
- Ensure no duplicates or missing sections.
- Submit only when all required sections are added exactly once.