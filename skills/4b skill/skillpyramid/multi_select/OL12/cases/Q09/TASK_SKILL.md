# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
1. Evaluate the employee's cross-city move status and relocation support request.
2. Check for mandatory sections related to onboarding and relocation.
3. Exclude sections not explicitly required by the facts or policy.

## Retrieved Lessons
- **Relocation support (e)** is required when the employee is moving (cross_city_move: true) and has requested support (support_requested: true).
- **Onboarding contact (b)** is mandatory for coordination during onboarding.
- **Appointment (a)** is required for the welcome letter and onboarding scheduling.
- **Training schedule (c)** and **equipment handover (d)** are excluded due to false facts.
- **Remote access (f)** and **referral/anniversary benefits (x, y)** are not required based on the provided facts.

## Execution Checklist
- **Add "a" (Appointment)**: Required for onboarding scheduling.
- **Add "b" (Onboarding contact)**: Mandatory for coordination.
- **Add "e" (Relocation support)**: Required due to cross-city move and support request.
- **Exclude "c", "d", "f", "x", "y"**: Not supported by facts or policy.

## Cautions
- Policy may differ from literal interpretations of option names; always verify against facts.
- Cross-city move and support request directly justify relocation support (e).
- Onboarding contact (b) is essential for coordination, even if not explicitly stated.
- Avoid adding sections not explicitly required by the facts or policy.