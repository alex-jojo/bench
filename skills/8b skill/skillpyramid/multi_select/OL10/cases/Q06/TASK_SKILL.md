# Onboarding Section Selection for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for remote employees based on their attributes and policy rules.

## Possible Strategies
1. Always include "Appointment (a)" as it is mandatory for all onboarding workflows.
2. Include "Training schedule (c)" if the employee requires any training, even if cohort training is explicitly denied.
3. Include "Remote access (f)" if the employee works remotely, as it aligns with their usual working pattern.
4. Exclude sections not directly tied to the employee's attributes, such as "Relocation support (e)" when no relocation is needed.

## Retrieved Lessons
- **Appointment (a)** is always required for onboarding workflows (confirmed by reward in step 1).
- **Training schedule (c)** is required when cohort training is not attended (cohort_training = false), as the policy allows for alternative training schedules.
- **Remote access (f)** is necessary for employees who usually work remotely (normally_remote = true).

## Execution Checklist
- **Add "a" (Appointment)** first, as it is always required.
- **Add "c" (Training schedule)** next, as the employee may require training despite cohort training being false.
- **Add "f" (Remote access)** to accommodate the employee's remote work setup.
- **Avoid adding "e" (Relocation support)** since the employee is not moving cities and has not requested relocation support.

## Cautions
- Do not assume section requirements based on names; strictly follow policy dependencies.
- Ensure no unneeded sections are added, as they may lead to task failure.
- Prioritize sections directly tied to the employee's attributes and policy rules.

Current observations and environment feedback always override this skill.