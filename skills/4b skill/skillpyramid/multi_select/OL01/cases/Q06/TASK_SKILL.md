# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `normally_remote: true`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `normally_remote: true` → include section `f`).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `access_slot: 2027-02-15 09:30 UTC`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude section `c`).

## Retrieved Lessons
- **Always Required Sections**: Section `a` (position/start date) and section `b` (contact info) are always required regardless of attributes.
- **Attribute-Driven Sections**: Section `f` (access slot) is required when `normally_remote: true`. Section `d` (handover method/date) is required when `cross_city_move: false`.
- **Exclusion Rules**: Sections `c` (training), `e` (relocation), and `g` (benefits) are excluded based on attribute values.

## Execution Checklist
- **Section a**: Include `position` and `start_date` from the reference.
- **Section b**: Include `contact_name` and `contact_email` from the reference.
- **Section d**: Include `handover_method` and `handover_date` from the reference.
- **Section f**: Include `access_slot` from the reference.
- **Verify**: Ensure no sections are duplicated and all fields match the reference.

## Cautions
- **Attribute-Driven Inclusion**: Only include sections if their attributes are true or fields are explicitly provided in the reference.
- **Duplicate Check**: Duplicates of sections invalidate the draft, even if the first copy is correct.
- **Relocation Sections**: Relocation sections (e.g., `e`) are required only when `cross_city_move` and `support_requested` are true.
- **Benefits Sections**: Benefits sections (e.g., `g`) are included only if `company_equipment` is true.

Current observations and environment feedback always override this skill.