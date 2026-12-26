# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding letter preparation based on employee attributes (cohort training, cross-city move, support requested) and company policy.

## Possible Strategies
1. Identify always-required sections (a, b) and conditionally-required sections (c, e) based on flags.
2. Verify field values from work_order.reference for each section.
3. Submit only when all required sections are correctly included without duplicates.

## Retrieved Lessons
- **multi-select-ol01-r12** confirms sections a (position/start date), b (contact info), c (training details), and e (relocation details) are required when:
  - `cohort_training: true` → section c
  - `cross_city_move: true` AND `support_requested: true` → section e
- **multi-select-ol01-r02** confirms sections a and b are always required.
- **multi-select-ol01-r20** emphasizes exact field value matching from work_order.reference (e.g., `access_slot` must match precisely).

## Execution Checklist
1. **Always include sections a and b**:
   - Section a: Use `position` and `start_date` from work_order.reference.
   - Section b: Use `contact_name` and `contact_email` from work_order.reference.
2. **Include section c if `cohort_training: true`**:
   - Use `training_session` and `training_date` from work_order.reference.
3. **Include section e if `cross_city_move: true` AND `support_requested: true`**:
   - Use `relocation_contact` and `relocation_deadline` from work_order.reference.
4. **Exclude sections not triggered by flags**:
   - Section d (handover details) is excluded because `company_equipment: false`.
   - Section f (access slot) is excluded because `normally_remote: false`.
5. **Verify all field values match work_order.reference exactly** (e.g., `relocation_deadline` must be "2027-03-22").
6. **Call submit() when all required sections are written once** (no duplicates).

## Cautions
- **Exact field values are mandatory** (e.g., incorrect `relocation_deadline` invalidates the entire letter).
- **Duplicate sections earn zero credit** (e.g., writing section a twice).
- **Unnecessary sections (e.g., referral_code) must be excluded** even if present in reference data.
- **Section order is unrestricted**, but submission requires completeness.

Current observations and environment feedback always override this skill.