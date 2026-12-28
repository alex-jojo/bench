# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. **Check cohort_training**: If true, include section `c` (Training schedule).
2. **Check cross_city_move**: If true, include section `d` (Equipment handover) regardless of company_equipment.
3. **Check support_requested**: If true, include section `e` (Relocation support).
4. **Check normally_remote**: If true, include section `f` (Remote access).
5. **Check company_equipment**: If true, include section `d` (Equipment handover).

## Retrieved Lessons
- **cohort_training = true** → Include `c` (Training schedule).
- **cross_city_move = false** → Do not include `d` (Equipment handover).
- **support_requested = false** → Do not include `e` (Relocation support).
- **normally_remote = false** → Do not include `f` (Remote access).
- **company_equipment = false** → Do not include `d` (Equipment handover).

## Execution Checklist
- **cohort_training**: true → Add `c`.
- **cross_city_move**: false → Skip `d`.
- **support_requested**: false → Skip `e`.
- **normally_remote**: false → Skip `f`.
- **company_equipment**: false → Skip `d`.

## Cautions
- Avoid assuming sections are required based on names alone; strictly follow policy and facts.
- Section `a` (Appointment) is required for new hires, but policy does not explicitly mandate it unless confirmed by the task context.
- Section `x` (Referral award) and `y` (Anniversary benefit) are not supported by the provided facts and should be excluded unless explicitly required by policy.