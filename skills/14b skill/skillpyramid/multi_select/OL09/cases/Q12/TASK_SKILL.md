# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selection-based onboarding configuration to ensure all required sections are included based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the company's fixed policy using the five facts (cohort training, company equipment, cross-city move, support requested, normally remote) to determine required sections. Prioritize sections directly tied to factual conditions.

## Retrieved Lessons
- **multi-select-ol09-r15** establishes that **d (Equipment handover)** is required when `company_equipment = true`, **e (Relocation support)** when `support_requested = true`, **c (Training schedule)** when `cohort_training = true`, and **f (Remote access)** when `normally_remote = true`. **a (Appointment)** is always required for onboarding.
- **multi-select-ol09-r03** confirms **e**, **d**, and **f** are required when their respective facts are true, while **x** and **y** are unrelated to the current facts.
- **multi-select-ol09-r18** notes that **a** is universally required, but **x** and **y** are not supported here.

## Execution Checklist
1. **Add "a" (Appointment)**: Always required for onboarding tasks.
2. **Add "c" (Training schedule)**: Required when `cohort_training = true`.
3. **Add "d" (Equipment handover)**: Required when `company_equipment = true`.
4. **Add "e" (Relocation support)**: Required when `support_requested = true` and `cross_city_move = true` (policy may require both conditions).
5. **Add "f" (Remote access)**: Required when `normally_remote = true`.
6. **Exclude "x" and "y"**: Not supported by current facts (no referrals or anniversary benefits mentioned).
7. **Submit** when all required sections are included exactly once.

## Cautions
- Do not assume section requirements based on name similarity (e.g., "Relocation support" ≠ `support_requested` alone).
- Avoid adding sections like **x** and **y** unless explicitly required by policy.
- Ensure no duplicates or missing sections in the draft before submission.

Current observations and environment feedback always override this skill.