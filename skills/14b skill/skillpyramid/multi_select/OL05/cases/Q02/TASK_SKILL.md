# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring required sections are included based on company policy and employee attributes.

## Possible Strategies
1. **Always include sections a, b, d, and f** when their required fields are present in the reference data (position/start date, contact info, handover method/date, access slot).
2. **Include section c (training details)** when `training_session` and `training_date` are provided in the reference, even if `cohort_training` is true.
3. **Exclude sections for relocation support** when `support_requested` is false, even if `cross_city_move` is true.
4. **Exclude sections for company equipment** when `company_equipment` is false.

## Retrieved Lessons
- **multi-select-ol05-r07**: Confirmed that sections a, b, d, and f are always required if their reference fields are present. Section e (relocation) is excluded when `support_requested` is false.
- **multi-select-ol05-r13**: Section d is included when handover_method and handover_date are present, regardless of `company_equipment`.
- **multi-select-ol05-r08**: Section c is included when `training_session` and `training_date` are in the reference, even if `cohort_training` is true.

## Execution Checklist
1. **Check reference data** for presence of `position`, `start_date`, `contact_name`, `contact_email`, `handover_method`, `handover_date`, `access_slot`, `training_session`, and `training_date`.
2. **Write section a** with `position` and `start_date` from reference.
3. **Write section b** with `contact_name` and `contact_email` from reference.
4. **Write section c** if `training_session` and `training_date` are present (use values from reference).
5. **Write section d** with `handover_method` and `handover_date` from reference.
6. **Write section f** with `access_slot` from reference.
7. **Exclude sections for relocation support** (`support_requested` is false) and **company equipment** (`company_equipment` is false).
8. **Call submit()** when all required sections are correctly written.

## Cautions
- **Duplicate sections** earn zero credit. Ensure each required section is written only once.
- **Incorrect field values** invalidate sections even if the correct section ID is used.
- **Section order is irrelevant**, but submission must occur after all required sections are correctly written.
- **Do not include sections** for `relocation_contact`, `relocation_deadline`, or `referral_code` when their corresponding flags are not met (e.g., `support_requested` is false).

Current observations and environment feedback always override this skill.