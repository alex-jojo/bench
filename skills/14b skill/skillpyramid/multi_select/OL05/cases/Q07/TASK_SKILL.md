# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters using conditional logic based on employee attributes and reference data.

## Possible Strategies
Evaluate each catalog section against inclusion policy using reference data fields and attribute flags. Include sections based on observed rules from historical trajectories.

## Retrieved Lessons
- **multi-select-ol05-r06**: Sections a, b, d, e, and f are conditionally included based on attributes like `cross_city_move`, `training_date`, and `normally_remote`.
- **multi-select-ol05-r08**: Sections are included based on the presence of specific fields in the reference data (e.g., `training_session`, `access_slot`).
- **multi-select-ol05-r17**: Sections a and b are always required, while sections d and e are conditionally included based on `company_equipment` and `cross_city_move`.

## Execution Checklist
1. **Always include sections a and b** (position/start date, contact info) as they are required unconditionally.
2. **Include section d** (handover method/date) if `handover_method` and `handover_date` are present in the reference data.
3. **Include section e** (relocation contact/deadline) **only if** `cross_city_move` is true **and** `support_requested` is true. In this case, `support_requested` is false, so section e is excluded.
4. **Include section f** (access slot) if `access_slot` is explicitly provided in the reference data.
5. **Include section c** (training details) if `training_session` and `training_date` are present in the reference data, regardless of `cohort_training` status.

## Cautions
- **Section e** is excluded when `support_requested` is false, even if `cross_city_move` is true.
- **Section c** is included based on reference data fields, not flags like `cohort_training`.
- **Duplicate sections** or missing required sections result in zero credit.
- Ensure all field values are copied exactly from the work order to avoid invalidating the letter.

Current observations and environment feedback always override this skill.