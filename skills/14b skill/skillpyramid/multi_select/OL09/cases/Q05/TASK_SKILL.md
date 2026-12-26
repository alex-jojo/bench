# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (from a catalog) based on employee facts and company policy rules.

## Possible Strategies
1. Parse the five facts from the work_order.
2. Evaluate each catalog section against policy rules using the facts.
3. Add required sections one at a time using `add_section(section)`.
4. Submit when all required sections are added.

## Retrieved Lessons
- From **multi-select-ol09-r15**: 
  - **Training schedule (c)** is required when `cohort_training = true`.
  - **Remote access (f)** is required when `normally_remote = true`.
  - **Appointment (a)** is required for onboarding tasks like welcome letters.
- From **multi-select-ol09-r17**:
  - **Relocation support (e)** is required only when `support_requested = true`.
  - **Equipment handover (d)** is required only when `company_equipment = true`.
- From **multi-select-ol09-r14**:
  - **Onboarding contact (b)** is not universally required and may depend on untested policy rules.
  - **Referral award (x)** and **Anniversary benefit (y)** are not supported by the current facts.

## Execution Checklist
1. **Check `cohort_training`**: If true, add **c (Training schedule)**.
2. **Check `normally_remote`**: If true, add **f (Remote access)**.
3. **Check `company_equipment`**: If true, add **d (Equipment handover)**.
4. **Check `support_requested`**: If true, add **e (Relocation support)**.
5. **Check for onboarding tasks**: If the task involves a welcome letter, add **a (Appointment)**.
6. **Exclude irrelevant sections**: Do not add **x (Referral award)** or **y (Anniversary benefit)** unless explicitly required by policy.

## Cautions
- Do not assume section requirements based on names alone; strictly follow policy rules.
- Verify each section against the facts independently.
- Avoid adding sections not explicitly required by the policy.
- If `cross_city_move = false`, **e (Relocation support)** is excluded even if `support_requested = true`.
- The inclusion of **a (Appointment)** depends on the specific onboarding task (e.g., preparing a welcome letter).

Current observations and environment feedback always override this skill.