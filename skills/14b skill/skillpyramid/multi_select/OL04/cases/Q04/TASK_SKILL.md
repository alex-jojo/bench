# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding sections based on employee profile facts (cohort training, company equipment, cross-city move, support requested, normally remote).

## Possible Strategies
Evaluate each catalog entry against policy rules using provided facts to determine required sections. Prioritize sections directly tied to confirmed facts.

## Retrieved Lessons
- multi-select-ol04-r15: Sections "a" (Appointment) and "b" (Onboarding contact) are required for onboarding tasks. Section "e" (Relocation support) is conditionally required based on cross-city move status.
- multi-select-ol04-r05: Section "d" (Equipment handover) is required when company_equipment is true. Section "c" (Training schedule) is required when cohort_training is true.

## Execution Checklist
1. **Section "a" (Appointment):** Always required for onboarding tasks (rewarded in trajectory).
2. **Section "b" (Onboarding contact):** Required for onboarding (rewarded in trajectory).
3. **Section "c" (Training schedule):** Required when `cohort_training` is true (employee profile: true).
4. **Section "d" (Equipment handover):** Required when `company_equipment` is true (employee profile: true).
5. **Section "e" (Relocation support):** Not required (`cross_city_move` is false and `support_requested` is false).
6. **Sections "x" (Referral award) and "y" (Anniversary benefit):** Not required (no relevant facts).
7. **Section "f" (Remote access):** Not required (`normally_remote` is false).

## Cautions
- Do not assume sections are required based solely on name matches; strictly follow policy rules.
- Section "c" (Training schedule) may be conditionally required based on cohort training status, but verify policy linkage.
- Section "d" (Equipment handover) is explicitly required when company_equipment is true.
- Avoid adding sections not directly tied to confirmed facts (e.g., "x", "y").

Current observations and environment feedback always override this skill.