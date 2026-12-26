# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections (e.g., contact info, training, relocation) are required based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cohort_training`, `cross_city_move`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `cohort_training: true` → include training section).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `training_session`, `access_slot`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `support_requested: false` → exclude relocation sections).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Abstracts the common pattern of determining required sections based on attributes.
- **multi-select-ol01-r11**: Sections `a` (position/start date), `b` (contact info), `c` (training), and `d` (handover) are required based on attributes.
- **multi-select-ol01-r17**: `cross_city_move: true` → include section `d`; `support_requested: false` → exclude relocation sections.
- **multi-select-ol01-r08**: Sections `a`, `b`, and `f` (access slot) are required based on `support_requested` and `normally_remote`.

## Execution Checklist
1. **Attribute Check**: 
   - `cohort_training: true` → include training section (`c`).
   - `cross_city_move: false` → include handover section (`d`).
   - `support_requested: false` → exclude relocation sections (`e`).
   - `normally_remote: false` → exclude access slot section (`f`).
2. **Section Inclusion**:
   - **Section `a`**: Always required (position, start date).
   - **Section `b`**: Always required (contact name, email).
   - **Section `c`**: Required when `cohort_training: true`.
   - **Section `d`**: Required when `cross_city_move: false`.
3. **Field Validation**:
   - Use reference data for fields (e.g., `training_session`, `handover_method`).
   - Ensure `access_slot` aligns with `start_date` if `normally_remote: true`.
4. **Submit**: Call `submit()` after verifying all required sections are included with correct fields.

## Cautions
- **Attribute-Based Inclusion**: Sections are included only if their attributes are true or fields are explicitly provided in the reference.
- **Duplicate Check**: Duplicates of sections invalidate the draft, even if the first copy is correct.
- **Relocation Sections**: Required only when `cross_city_move: true` and `support_requested: true`.
- **Benefits Sections**: Included only if `company_equipment: true`, as per the reference.
- **Field Validation**: Ensure all fields match the reference data, especially for sections like `access_slot` and `relocation_deadline`.

Current observations and environment feedback always override this skill.