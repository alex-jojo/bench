# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cohort_training`, `normally_remote`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `cohort_training: true` → include training section).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `access_slot: 2027-02-08 11:00 UTC`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude training section).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Abstracts the common pattern of determining required sections based on employee attributes.
- **multi-select-ol01-r11**: Section `c` (training) is required when `cohort_training` is true. Section `d` (handover) is required when `cross_city_move` is false.
- **multi-select-ol01-r05**: Section `f` (access slot) is required when `normally_remote` is true.
- **multi-select-ol01-r08**: Section `a` (position/start date) and `b` (contact info) are always required.

## Execution Checklist
1. **Check `cohort_training`**: If true, include section `c` with `training_session` and `training_date`.
2. **Check `normally_remote`**: If true, include section `f` with `access_slot`.
3. **Check `cross_city_move`**: If false, include section `d` with `handover_method` and `handover_date`.
4. **Check `company_equipment`**: If true, include section `d` (even if `cross_city_move` is false).
5. **Check `support_requested`**: If true, include relocation sections (e.g., `e`), but this is not required here as `support_requested` is false.
6. **Always include**: Section `a` (position/start date) and `b` (contact info).

## Cautions
- Sections are included only if their attributes are true or fields are explicitly provided in the reference.
- Duplicates of sections invalidate the draft, even if the first copy is correct.
- Relocation sections are required only when `cross_city_move` and `support_requested` are true.
- Benefits sections are included only if `company_equipment` is true, as per the reference.

Current observations and environment feedback always override this skill.