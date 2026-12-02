# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `support_requested: true`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `support_requested: true` → include relocation sections).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `relocation_deadline: 2027-03-08`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `normally_remote: false` → exclude access slot section).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Abstracts the common pattern of determining required sections based on attributes.
- **multi-select-ol01-r05**: Relocation sections are required when `support_requested: true`, even if `cross_city_move: false`.
- **multi-select-ol01-r08**: Sections `a`, `b`, and `f` are required based on `normally_remote` and `support_requested`.
- **multi-select-ol01-r11**: Section `d` is required when `cross_city_move: false` and `company_equipment: true`.

## Execution Checklist
1. **Check `support_requested`**: If true, include relocation sections (`e` and `f`).
2. **Check `cross_city_move`**: If false, include handover section (`d`) if `company_equipment` is true.
3. **Check `normally_remote`**: If false, exclude access slot section (`f`).
4. **Check `cohort_training`**: If false, exclude training section (`c`).
5. **Include always-required sections**: `a` (position/start date) and `b` (contact info).

## Cautions
- Ensure sections are only included if they match the inclusion criteria.
- Verify field values from the reference sheet.
- Avoid duplicates or sections that don't apply.
- Relocation sections are required when `support_requested: true` regardless of `cross_city_move`.
- Access slot section (`f`) is only required when `normally_remote: true`.

Current observations and environment feedback always override this skill.