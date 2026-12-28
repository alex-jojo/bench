# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes (cohort training, cross-city move, support requested) and company policy.

## Possible Strategies
1. Check cohort training status for training schedule (c).
2. Verify cross-city move for appointment (a) and onboarding contact (b).
3. Assess support requested for relocation support (e).
4. Evaluate equipment needs for equipment handover (d).

## Retrieved Lessons
- **cohort_training is true** → **c (Training schedule)** is required.
- **cross_city_move is true** and **support_requested is true** → **e (Relocation support)** is required.
- **Appointment (a)** is required for onboarding coordination.
- **Onboarding contact (b)** is required for coordination with the new hire.
- **Equipment handover (d)** is not required because **company_equipment is false**.

## Execution Checklist
- **cohort_training**: true → Add **c (Training schedule)**.
- **cross_city_move**: true → Add **a (Appointment)**.
- **support_requested**: true → Add **e (Relocation support)**.
- **company_equipment**: false → Do not add **d (Equipment handover)**.
- **normally_remote**: false → Do not add **f (Remote access)**.
- **Referral award (x)** and **Anniversary benefit (y)**: No evidence → Do not add.

## Cautions
- Policy may differ from intuitive expectations; verify section requirements against facts, not just names.
- Ensure all sections are required based on the provided facts and not inferred from section names.