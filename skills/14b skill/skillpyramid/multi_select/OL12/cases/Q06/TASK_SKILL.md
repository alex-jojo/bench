# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding sections based on five employee facts and company policy rules.

## Possible Strategies
Evaluate each catalog entry against the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using policy rules. Check for mandatory, conditional, or excluded status for each section.

## Retrieved Lessons
- From multi-select-ol12-r17: Always verify policy rules against facts, not section names. For example, "Relocation support" (e) is required only when `support_requested = true`, not just because of `cross_city_move`.
- From multi-select-ol12-r03: Remote work status (`normally_remote = true`) may trigger specific section requirements like "Remote access" (f), but must be independently verified.

## Execution Checklist
1. Parse the five facts from the work_order.flags:
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: true

2. Evaluate each catalog entry:
   - **a (Appointment)**: No direct policy rule links this to any fact. Exclude unless policy explicitly requires it.
   - **b (Onboarding contact)**: No direct policy rule links this to any fact. Exclude unless policy explicitly requires it.
   - **c (Training schedule)**: Required only if `cohort_training = true`. Exclude.
   - **d (Equipment handover)**: Required only if `company_equipment = true`. Exclude.
   - **e (Relocation support)**: Required only if `support_requested = true` or `cross_city_move = true`. Exclude.
   - **f (Remote access)**: Required if `normally_remote = true` (based on multi-select-ol12-r09 evidence). Include.
   - **x (Referral award)** and **y (Anniversary benefit)**: No direct policy rule links to the current facts. Exclude.

3. Add section **f** (Remote access) to the draft.

4. Submit the draft when complete.

## Cautions
- Do not assume section requirements based on name matching (e.g., "Remote access" ≠ `normally_remote` unless explicitly stated in policy).
- Strictly follow policy rules for each section. Verify independently.
- Avoid adding sections not mandated by facts and policy.

Current observations and environment feedback always override this skill.