# Onboarding Section Selection for OL10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Always include "Appointment (a)" for onboarding processes.
2. Include "Training schedule (c)" if cohort training is required.
3. Include "Equipment handover (d)" when the company provides equipment.
4. Exclude sections not directly tied to explicit facts or policies.

## Retrieved Lessons
- **Appointment (a)**: Always required for onboarding (confirmed by policy and trajectory rewards).
- **Training schedule (c)**: Required when `cohort_training = true` (explicitly stated in the profile).
- **Equipment handover (d)**: Required when `company_equipment = true` (directly tied to the profile).
- **Relocation support (e)**: Excluded due to `cross_city_move = false` and `support_requested = false`.
- **Remote access (f)**: Excluded as `normally_remote = false`.

## Execution Checklist
1. **Add "a" (Appointment)** - Always required.
2. **Add "c" (Training schedule)** - Required due to `cohort_training = true`.
3. **Add "d" (Equipment handover)** - Required due to `company_equipment = true`.
4. **Submit** - Confirm all required sections are included.

## Cautions
- Avoid adding sections not explicitly tied to facts (e.g., "x" and "y").
- Prioritize policy over intuitive assumptions.
- Verify all five facts even if some appear irrelevant.

Current observations and environment feedback always override this skill.