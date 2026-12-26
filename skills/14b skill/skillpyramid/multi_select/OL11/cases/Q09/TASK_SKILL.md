# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the employee's attributes (cross_city_move=true, support_requested=true) using company policy rules that may not align with intuitive name matching. Check each section independently based on available facts.

## Retrieved Lessons
- onboarding-section-policy-logic: Evaluates sections against policy rules rather than name matching
- multi-select-ol11-r02: Handles cross-city move and support request attributes by explicitly requiring "Relocation support" (e) when support_requested is true

## Execution Checklist
1. **Relocation Support (e):** Required when `support_requested` is true. This fact is explicitly stated, so section **e** is mandatory.
2. **Appointment (a) and Onboarding Contact (b):** These may be universally required, but the policy emphasizes fact-based decisions. Since no facts explicitly tie them to the current scenario, they are excluded unless mandated by unstated rules.
3. **Training Schedule (c):** Only required if `cohort_training` is true (it is false here).
4. **Remote Access (f):** Required if `normally_remote` is true (it is false here).
5. **Equipment Handover (d):** Required if `company_equipment` is true (it is false here).
6. **Referral Award (x) and Anniversary Benefit (y):** Not tied to any of the current facts and are excluded.

## Cautions
- Do not assume sections are required based solely on name matching (e.g., "Anniversary benefit" (y) is not triggered by `cross_city_move`).
- Must strictly follow policy rules even when they conflict with intuitive expectations (e.g., "Training schedule" (c) is excluded when `cohort_training` is false).
- Must evaluate each section independently based on available facts (e.g., "Remote access" (f) is excluded when `normally_remote` is false).

Current observations and environment feedback always override this skill.