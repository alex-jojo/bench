# Onboarding Sections for Cross-City Moves

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for an employee moving between cities, based on provided facts and policy.

## Possible Strategies
1. Check the `cross_city_move` fact (true in this case).
2. Identify sections relevant to cross-city moves and onboarding processes.
3. Apply company policy to determine which sections are required.

## Retrieved Lessons
- **Appointment (a)** is required for onboarding processes, even if not explicitly tied to facts.
- **Onboarding contact (b)** is necessary for initial communication with the employee.
- **Relocation support (e)** is excluded because `support_requested` is false.
- **Equipment handover (d)** is untested and not required when `company_equipment` is false.
- **Training schedule (c)** is not required when `cohort_training` is false.

## Execution Checklist
- **Add "a" (Appointment)**: Required for onboarding processes.
- **Add "b" (Onboarding contact)**: Necessary for initial communication.
- **Do not add "c" (Training schedule)**: `cohort_training` is false.
- **Do not add "d" (Equipment handover)**: `company_equipment` is false.
- **Do not add "e" (Relocation support)**: `support_requested` is false.
- **Do not add "f" (Remote access)**: `normally_remote` is false.
- **Do not add "x" (Referral award)** and **"y" (Anniversary benefit)**: No evidence supports these.

## Cautions
- Do not assume sections are required based on names alone; follow policy guidelines.
- Cross-city moves may require additional sections beyond the basic onboarding process.
- Policy ambiguities may lead to untested sections being added or excluded.