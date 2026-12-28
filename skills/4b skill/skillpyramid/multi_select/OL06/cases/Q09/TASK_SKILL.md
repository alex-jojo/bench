# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. **Identify sections dependent on cross_city_move**: Since the employee is moving (cross_city_move: true), relocation support (e) is required.
2. **Identify sections dependent on support_requested**: The employee requested relocation support (support_requested: true), so e is required.
3. **Verify other sections based on facts**: Check each section independently against the policy and facts.

## Retrieved Lessons
- **Relocation support (e)** is required when cross_city_move is true and support_requested is true.
- **Appointment (a)** is required for onboarding coordination, especially when moving.
- **Training schedule (c)** is not required if cohort_training is false.
- **Equipment handover (d)** is not required if company_equipment is false.
- **Remote access (f)** is not required if normally_remote is false.
- **Referral award (x)** and **Anniversary benefit (y)** are not required as they are not tied to the facts.

## Execution Checklist
- **Add "a" (Appointment)**: Required for onboarding coordination.
- **Add "e" (Relocation support)**: Required due to cross_city_move and support_requested.
- **Do not add "c" (Training schedule)**: cohort_training is false.
- **Do not add "d" (Equipment handover)**: company_equipment is false.
- **Do not add "f" (Remote access)**: normally_remote is false.
- **Do not add "x" (Referral award)** and **"y" (Anniversary benefit)**: No evidence in the request.

## Cautions
- Policy may differ from expectations; verify each section's applicability independently.
- Only include sections that align with the provided facts and company policy.
- Avoid adding sections that are not explicitly supported by the facts.