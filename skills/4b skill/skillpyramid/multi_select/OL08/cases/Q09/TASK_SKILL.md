# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes such as cross-city moves and relocation support requests.

## Possible Strategies
1. Check if cross_city_move is true and include sections related to relocation.
2. Verify if support_requested is true and include relocation support.
3. Map attributes to required sections using policy and facts.

## Retrieved Lessons
- **Relocation Support (e):** Required when support_requested is true.
- **Equipment Handover (d):** Included regardless of company_equipment status based on policy.
- **Appointment (a):** Required for onboarding processes.
- **Onboarding Contact (b):** Necessary for initial communication with the employee.

## Execution Checklist
- **cross_city_move** is true → Include **e** (Relocation support).
- **support_requested** is true → Include **e** (Relocation support).
- **company_equipment** is false → Include **d** (Equipment handover) based on policy.
- **normally_remote** is false → Exclude **f** (Remote access).
- **cohort_training** is false → Exclude **c** (Training schedule).
- **Anniversary benefit (y)** and **Referral award (x)** are untested → Exclude.

## Cautions
- Do not assume sections are required based solely on option names; verify against policy and facts.
- Policy may require equipment handover (d) regardless of company_equipment status.
- Onboarding contact (b) is required for cross-city moves, even if not explicitly stated in facts.