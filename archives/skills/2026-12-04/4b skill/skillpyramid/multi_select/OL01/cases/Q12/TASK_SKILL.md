# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. Evaluate each section against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. Include sections that match at least two attributes, using the reference sheet for field values.
3. Always include sections that are explicitly required regardless of attributes (e.g., section a for position/start date).

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Abstracts the common pattern of determining required sections based on attributes.
- **multi-select-ol01-r05**: Sections are included based on explicit attribute matches (e.g., `support_requested` → relocation sections).
- **multi-select-ol01-r08**: Sections like `a` (position/start date) and `b` (contact info) are always required.

## Execution Checklist
1. **Attribute Evaluation**:
   - Check `cohort_training` (true) → include section `c` (training).
   - Check `company_equipment` (true) → include section `d` (handover).
   - Check `cross_city_move` (true) → include section `d` (handover) and `e` (relocation).
   - Check `support_requested` (true) → include section `b` (contact info) and `e` (relocation).
   - Check `normally_remote` (true) → include section `f` (access slot).

2. **Section Mapping**:
   - **Section a**: Always required (position, start date).
   - **Section b**: Required when `support_requested` is true.
   - **Section c**: Required when `cohort_training` is true.
   - **Section d**: Required when `cross_city_move` is true.
   - **Section e**: Required when `support_requested` and `cross_city_move` are true.
   - **Section f**: Required when `normally_remote` is true.

3. **Field Validation**:
   - Use reference data for fields (e.g., `access_slot`, `relocation_deadline`).
   - Ensure all required sections include correct fields from the reference.

4. **Duplicate Check**:
   - Verify that each section is included exactly once, with no duplicates.

5. **Exclusion Logic**:
   - Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training` false → exclude section `c`).

## Cautions
- Ensure fields are correctly filled based on reference sheet.
- Avoid adding extra sections; only include those required by attributes.
- Verify attribute matches before inclusion.
- Relocation sections (e.g., `e`) are required only when both `support_requested` and `cross_city_move` are true.
- Benefits sections are included only if `company_equipment` is true, as per the reference.

Current observations and environment feedback always override this skill.