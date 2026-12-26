# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding configuration based on employee profile facts and company policy rules.

## Possible Strategies
Evaluate each catalog entry against the five boolean facts using conditional logic rather than name similarity. Add required sections one at a time based on evidence from the work order.

## Retrieved Lessons
- From multi-select-ol09-r15: Training schedule (c) is required when `cohort_training` is true, and Appointment (a) is required for onboarding tasks like welcome letters.
- From multi-select-ol09-r17: Sections like Equipment handover (d) and Relocation support (e) are conditionally required based on `company_equipment` and `support_requested` respectively.
- From multi-select-ol09-r14: Appointment (a) and Onboarding contact (b) may be universally required, but this requires validation against current facts.

## Execution Checklist
1. Parse the five boolean facts from the work order:
   - cohort_training (true)
   - company_equipment (false)
   - cross_city_move (false)
   - support_requested (false)
   - normally_remote (false)

2. Evaluate each catalog entry against the facts:
   - **a (Appointment)**: Required for onboarding tasks like preparing a welcome letter.
   - **c (Training schedule)**: Required when `cohort_training` is true.
   - **d (Equipment handover)**: Excluded since `company_equipment` is false.
   - **e (Relocation support)**: Excluded since `support_requested` is false and `cross_city_move` is false.
   - **f (Remote access)**: Excluded since `normally_remote` is false.
   - **x (Referral award)** and **y (Anniversary benefit)**: Excluded as they have no factual basis in this case.

3. Add required section IDs to the draft one at a time using `add_section(section)`.

4. Submit when all required sections (a and c) are included using `submit()`.

## Cautions
- Do not assume section requirements based on name similarity; strictly follow policy rules.
- Verify each section independently against the facts.
- Avoid adding sections like x or y unless explicitly required by policy or facts.

Current observations and environment feedback always override this skill.