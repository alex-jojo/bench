# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on employee attributes.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required.
2. Include section c (training details) when `cohort_training` is true.
3. Include section d (handover method/date) when `company_equipment` is true.
4. Exclude relocation-related sections when `cross_city_move` is false.
5. Avoid sections tied to unmet conditions (e.g., `support_requested: false` excludes referral code sections).

## Retrieved Lessons
- From multi-select-ol09-r14: Sections a and b are always required, and section d is triggered by `company_equipment: true`.
- From multi-select-ol09-r08: Section c is conditionally required based on `cohort_training: true`.
- From multi-select-ol09-r02: Section x (referral code) is excluded when `support_requested` and `cross_city_move` are both false.

## Execution Checklist
1. **Verify always-required sections**: Write sections a and b with fields from `work_order.reference.position`, `start_date`, `contact_name`, and `contact_email`.
2. **Check cohort_training flag**: If true, write section c with `training_session` and `training_date` from reference.
3. **Check company_equipment flag**: If true, write section d with `handover_method` and `handover_date` from reference.
4. **Exclude unneeded sections**: Do not include sections related to relocation (e.g., `relocation_contact`, `relocation_deadline`) when `cross_city_move: false`.
5. **Avoid referral code sections**: Exclude `referral_code` when `support_requested: false` and `cross_city_move: false`.
6. **Submit only when complete**: Ensure exactly one copy of each required section (a, b, c, d) is written with correct fields.

## Cautions
- Strictly follow inclusion rules to avoid extra sections (e.g., do not add section e without `cross_city_move: true`).
- Field values must exactly match `work_order.reference` data (e.g., `training_session: "TR-7317"`).
- Submission requires perfect completeness; even one missing or incorrect section will fail the task.
- A single example cannot confirm universal rules—always verify against current flags.

Current observations and environment feedback always override this skill.