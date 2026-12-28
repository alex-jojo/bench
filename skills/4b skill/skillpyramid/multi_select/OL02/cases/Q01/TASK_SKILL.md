# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for onboarding based on employee flags and catalog rules.

## Possible Strategies
1. Evaluate each catalog entry's dependency on the five facts.
2. Apply sections that are always required or depend on false facts.
3. Ensure no duplicates or missing sections.

## Retrieved Lessons
- **a (Appointment)** and **b (Onboarding contact)** are always required for onboarding, regardless of the facts.
- **c (Training schedule)** is only required if cohort_training is true (which is false in this case).
- **d (Equipment handover)** is only required if company_equipment is true (which is false).
- **e (Relocation support)** is only required if support_requested is true (which is false).
- **f (Remote access)** is only required if normally_remote is true (which is false).
- **x (Referral award)** and **y (Anniversary benefit)** are untested possibilities not directly tied to the employee's conditions.

## Execution Checklist
- Check if **a** and **b** are always required for onboarding.
- Verify that **c**, **d**, **e**, **f**, **x**, and **y** depend on specific facts that are false.
- Ensure no extra or missing sections are added.

## Cautions
- Do not assume section requirements based on names. Verify each section's policy independently.
- The policy may allow untested possibilities, but they should be excluded unless explicitly supported by the facts.
- Always align with the provided facts and catalog rules.