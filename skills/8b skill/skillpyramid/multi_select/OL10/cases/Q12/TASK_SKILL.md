# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. **Always include "Appointment (a)"** as it is required for all onboarding processes.
2. **Include "Training schedule (c)"** if the employee attends cohort training (`cohort_training = true`).
3. **Include "Equipment handover (d)"** when the company issues equipment (`company_equipment = true`).
4. **Include "Relocation support (e)"** if the employee has requested relocation support (`support_requested = true`) and is moving cross-city (`cross_city_move = true`).
5. **Exclude "Remote access (f)"** since the employee is already normally remote (`normally_remote = true`), and the policy does not mandate it in this scenario.

## Retrieved Lessons
- **multi-select-ol10-r20** confirms that "Training schedule (c)" and "Relocation support (e)" are required based on `cohort_training` and `support_requested`/`cross_city_move`.
- **multi-select-ol10-r05** highlights that "Equipment handover (d)" is required when `company_equipment = true`, regardless of other factors.
- **multi-select-ol10-r17** clarifies that "Remote access (f)" is not required when `normally_remote = true`.

## Execution Checklist
1. **Add "a" (Appointment)** - Required for all onboarding workflows.
2. **Add "c" (Training schedule)** - Required due to `cohort_training = true`.
3. **Add "d" (Equipment handover)** - Required due to `company_equipment = true`.
4. **Add "e" (Relocation support)** - Required due to `support_requested = true` and `cross_city_move = true`.
5. **Submit** - Ensure all required sections are added exactly once.

## Cautions
- Avoid adding "f" (Remote access) when `normally_remote = true`, as the policy does not mandate it.
- Ensure no duplicates or missing sections, as this will fail the task.
- Verify all fact combinations against policy rules before selection.

Current observations and environment feedback always override this skill.