# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee facts and company policy.

## Possible Strategies
Use the five employee facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections. Delegate to the onboarding-requirements skill for fact-driven decisions.

## Retrieved Lessons
- **onboarding-requirements**: Determines sections based on employee facts and policy.
- **multi-select-ol01-r03**: Delegates to onboarding-requirements for fact-driven decisions.
- **multi-select-ol01-r05**: Uses onboarding-requirements to determine sections based on employee facts.

## Execution Checklist
1. **cohort_training** is true → Add **c (Training schedule)**.
2. **company_equipment** is false → Do not add **d (Equipment handover)**.
3. **cross_city_move** is false → Do not add **e (Relocation support)**.
4. **support_requested** is false → Do not add **e (Relocation support)**.
5. **normally_remote** is false → Do not add **f (Remote access)**.

## Cautions
- Do not assume section requirements based on option names; rely on policy and facts.
- Ensure sections are added exactly when their corresponding facts are true.
- Exclude sections not explicitly required by the policy.
- The start date (2027-05-31) is part of the work_order but not the facts, so **a (Appointment)** is not required.