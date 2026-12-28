# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile facts and policy guidelines.

## Possible Strategies
Evaluate each section's dependency on the provided facts and apply based on retrieved skill patterns.

## Retrieved Lessons
- **multi-select-ol12-r09**: Sections a (Appointment), c (Training schedule), and e (Relocation support) are required when support is requested.
- **multi-select-ol12-r16**: Section e (Relocation support) is required when support is requested.
- **multi-select-ol12-r05**: Section e (Relocation support) is required when support is requested, regardless of cross-city move status.

## Execution Checklist
1. **Check support_requested**: True → Include section e (Relocation support).
2. **Check normally_remote**: False → Exclude section f (Remote access).
3. **Check cohort_training**: False → Exclude section c (Training schedule).
4. **Check company_equipment**: False → Exclude section d (Equipment handover).
5. **Check cross_city_move**: False → Exclude section e (Relocation support) if not requested, but support_requested is true → Include e.
6. **Check normally_remote**: False → Exclude section f (Remote access).
7. **Check cross_city_move**: False → Exclude section e (Relocation support) if not requested, but support_requested is true → Include e.
8. **Check referral award (x) and anniversary benefit (y)**: No evidence links these to current facts → Exclude.

## Cautions
- Do not assume section names directly correlate to facts; follow explicit policy rules and retrieved skill patterns.
- Verify section applicability based on explicit policy rules and factual dependencies.
- Exclude sections not explicitly required by the facts or policy.