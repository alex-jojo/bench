# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile facts and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts and apply according to company policy.

## Retrieved Lessons
- **a (Appointment)** is required for preparing a welcome letter for a new employee.
- **b (Onboarding contact)** is required for onboarding processes.
- **d (Equipment handover)** is required because company_equipment is true.
- **e (Relocation support)** is not required as support_requested and cross_city_move are false.
- **f (Remote access)** is not required as normally_remote is false.
- **x (Referral award)** and **y (Anniversary benefit)** are not applicable to this scenario.

## Execution Checklist
- Check if company_equipment is true (required for d).
- Confirm onboarding contact (b) is needed for new hires.
- Ensure appointment (a) is required for welcome letter preparation.
- Exclude relocation support (e) as no move or request is present.
- Avoid remote access (f) as the employee works on-site.

## Cautions
- Do not assume section requirements based on option names; strictly follow facts and policy.
- Verify each section's applicability against the provided facts.
Current observations and environment feedback always override this skill.