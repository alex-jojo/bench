# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
- Check the employee's attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
- Apply company policy to determine which sections are required
- Avoid assuming sections are required based on names alone

## Retrieved Lessons
- **cohort_training is true** → **c (Training schedule)** is required.
- **company_equipment is true** → **d (Equipment handover)** is required.
- **cross_city_move is false** and **support_requested is false** → **e (Relocation support)** is not required.
- **normally_remote is false** → **f (Remote access)** is not required.
- **x (Referral award)** and **y (Anniversary benefit)** are not required based on the given facts.

## Execution Checklist
- Check if **cohort_training** is true → add **c (Training schedule)** if true.
- Check if **company_equipment** is true → add **d (Equipment handover)** if true.
- Check if **cross_city_move** is true and **support_requested** is true → add **e (Relocation support)** if both are true.
- Check if **normally_remote** is true → add **f (Remote access)** if true.
- Do not add **x (Referral award)** or **y (Anniversary benefit)** unless explicitly required by policy.

## Cautions
- Avoid assuming sections are required based on names alone; follow policy guidelines.
- The policy may allow flexibility beyond explicit attributes, but the given facts should be the primary basis for selection.
- If in doubt, consult the company's fixed policy for specific requirements.