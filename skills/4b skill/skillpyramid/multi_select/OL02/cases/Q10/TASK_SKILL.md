# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's applicability using the five facts and policy guidelines. Check for direct matches to facts and apply policy rules.

## Retrieved Lessons
- **multi-select-ol02-r02**: Required sections include a (Appointment), b (Onboarding contact), c (Training schedule), and d (Equipment handover) when cross_city_move and cohort_training are true.
- **multi-select-ol02-r04**: Relocation support (e) is required for cross-city moves and support requests.
- **multi-select-ol02-r01**: Onboarding contact (b) is needed for cross-city moves.
- **multi-select-ol02-r07**: Appointment (a) is required for onboarding.

## Execution Checklist
1. **cohort_training** is true → Include **c (Training schedule)**.
2. **cross_city_move** is true → Include **e (Relocation support)**.
3. **support_requested** is true → Include **e (Relocation support)**.
4. **company_equipment** is false → Exclude **d (Equipment handover)**.
5. **normally_remote** is false → Exclude **f (Remote access)**.
6. **Referral award (x)** and **Anniversary benefit (y)** are untested and excluded.

## Cautions
- Policy may differ from literal interpretations of section names; always verify against facts.
- Untested possibilities like x and y should be excluded unless explicitly supported.
- Ensure no duplicates or extraneous sections are added.