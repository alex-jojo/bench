# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision making to identify required onboarding sections based on employee profile flags

## Possible Strategies
Evaluate each catalog entry against the five boolean facts using company policy to determine inclusion. Check for sections that are always required, conditionally required, or never required based on the provided evidence.

## Retrieved Lessons
- **multi-select-ol07-r02**: Sections d, e, and f are conditionally required based on specific facts (company_equipment, support_requested, normally_remote). When these facts are false, these sections are excluded.
- **multi-select-ol07-r04**: Sections e and f are required when their respective facts are true. When facts are false, these sections are excluded.
- **multi-select-ol07-r06**: Sections a, c, d, x are conditionally required under specific fact combinations. When these facts are false, these sections are excluded.
- **multi-select-ol07-r13**: Sections e and f are reliably tied to specific facts. Sections a and d may depend on implicit or fixed policies, but their inclusion in this case does not confirm universal rules.
- **multi-select-ol07-r14**: Sections a, b, d, f, y were included in a successful case, but this was under different conditions where some facts were true.
- **multi-select-ol07-r15**: Sections a and b are always required regardless of conditions. Sections c, d, e, x, y are excluded when their respective facts are false.

## Execution Checklist
1. Check if `cohort_training` is true: If yes, consider section c (Training schedule).
2. Check if `company_equipment` is true: If yes, consider section d (Equipment handover).
3. Check if `support_requested` is true: If yes, consider section e (Relocation support).
4. Check if `normally_remote` is true: If yes, consider section f (Remote access).
5. Always include sections a (Appointment) and b (Onboarding contact) as they are universally required.
6. Exclude sections x (Referral award) and y (Anniversary benefit) as they are unrelated to the provided facts.

## Cautions
- Do not assume section requirements based on names alone; strictly follow policy dependencies.
- A single example cannot establish universal rules. Always verify against policy and facts for new cases.
- The inclusion of sections a and b as always required is based on retrieved skill evidence, but this should be confirmed against the latest policy documentation.

Current observations and environment feedback always override this skill.