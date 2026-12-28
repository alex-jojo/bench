# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Check each section's dependency on the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Apply sections based on the company's fixed policy, which may require sections regardless of fact values.
3. Avoid assuming section names directly correlate with facts; follow policy guidelines strictly.

## Retrieved Lessons
- **multi-select-ol06-r12**: Relocation support (e) is required if the employee is moving (cross_city_move = true) and has requested support (support_requested = true).
- **multi-select-ol06-r06**: Sections like "e" (Relocation support) may be included even if support is not explicitly requested, but this is untested and depends on policy.
- **multi-select-ol06-r16**: "Appointment" (a) is required for onboarding coordination, and "Training schedule" (c) is required if cohort_training is true.

## Execution Checklist
- **Check** if support_requested is true → include "e" (Relocation support).
- **Check** if cross_city_move is true → include "e" (Relocation support) if support is requested.
- **Check** if cohort_training is false → exclude "c" (Training schedule).
- **Check** if company_equipment is false → exclude "d" (Equipment handover).
- **Check** if normally_remote is false → exclude "f" (Remote access).
- **Check** if support_requested is true → include "e" (Relocation support).
- **Check** if onboarding is required → include "a" (Appointment) and "b" (Onboarding contact).

## Cautions
- Do not assume "Relocation support" (e) is required solely based on cross_city_move = true; it depends on support_requested.
- "Training schedule" (c) is required only if cohort_training is true.
- "Equipment handover" (d) is required only if company_equipment is true.
- "Remote access" (f) is required only if normally_remote is true.
- "Referral award" (x) and "Anniversary benefit" (y) are untested and not explicitly tied to the facts.