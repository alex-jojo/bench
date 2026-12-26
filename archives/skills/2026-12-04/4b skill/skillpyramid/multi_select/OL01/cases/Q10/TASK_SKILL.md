# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common pattern of determining required onboarding letter sections based on employee attributes, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cross_city_move: true`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `support_requested: true` → include relocation sections).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `access_slot: 2027-03-15 14:00 UTC`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude training section).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Attribute-based section selection.
- **multi-select-ol01-r05**: Work order flag evaluation.
- **multi-select-ol01-r08**: Section inclusion rules.

## Execution Checklist
1. **Check cross_city_move flag**: Include handover details (section d) when true.
2. **Check support_requested flag**: Include relocation sections (section e) when true.
3. **Check cohort_training flag**: Include training details (section c) when true.
4. **Verify other attributes**: Ensure sections like access slot (section f) are included based on normally_remote status.
5. **Validate fields**: Use reference data for all included sections (e.g., `relocation_contact`, `training_session`).

## Cautions
- Incorrect section inclusion can prevent credit even if other sections are correct.
- Order doesn't matter but all required sections must be present with correct fields.
- Relocation sections are required only when `cross_city_move` and `support_requested` are true.
- Benefits sections are included only if `company_equipment` is true, as per the reference.

Current observations and environment feedback always override this skill.