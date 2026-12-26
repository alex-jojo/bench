# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on policy dependencies and employee facts.

## Possible Strategies
1. Parse the five boolean facts from the work order
2. Evaluate each catalog entry against the policy's dependency rules
3. Add required section IDs one at a time using add_section
4. Submit when all required sections are selected

## Retrieved Lessons
- multi-select-ol04-r15: Appointment (a) and Onboarding contact (b) are consistently required for onboarding tasks.
- multi-select-ol04-r05: Training schedule (c) is required when cohort_training is true, even if other conditions are false.

## Execution Checklist
- **Always add "a" (Appointment)**: Required for all onboarding tasks regardless of other factors.
- **Always add "b" (Onboarding contact)**: Mandatory for onboarding communication.
- **Add "c" (Training schedule)** if `cohort_training` is true: The employee will attend cohort training, so a training schedule is required.
- **Exclude "d" (Equipment handover)**: `company_equipment` is false, so no equipment is issued.
- **Exclude "e" (Relocation support)**: Both `support_requested` and `cross_city_move` are false.
- **Exclude "f" (Remote access)**: `normally_remote` is false, so remote access is not required.
- **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)**: No facts support these sections in this context.

## Cautions
- Do not assume section requirements based solely on name matches; strictly follow policy dependencies and fact evaluations.
- Verify each catalog entry independently against the policy's dependency rules.
- If `cohort_training` is true, ensure "c" (Training schedule) is included, even if other conditions are false.

Current observations and environment feedback always override this skill.