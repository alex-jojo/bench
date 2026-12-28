# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's applicability using the five facts and policy guidelines.

## Retrieved Lessons
- **company_equipment** is true → **d (Equipment handover)** is required.
- **cross_city_move** is true → **a (Appointment)** is required for coordination.
- **onboarding contact** is required for a welcome letter, as the employee is new.
- **normally_remote** is true, but **f (Remote access)** is not explicitly required by policy.

## Execution Checklist
- **add_section("a")**: Required for cross-city move coordination.
- **add_section("b")**: Required for onboarding contact (welcome letter).
- **add_section("d")**: Required for company equipment issuance.
- **do not add "e"**: Support requested is false, and policy does not enforce relocation support without a request.
- **do not add "f"**: Policy does not explicitly require remote access for normally_remote status.

## Cautions
- Policy may require sections beyond name implications; verify each section against facts.
- Avoid adding untested or irrelevant sections like "x" or "y".
- Ensure each required section is added exactly once.