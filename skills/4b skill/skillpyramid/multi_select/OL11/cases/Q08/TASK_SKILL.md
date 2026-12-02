# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are written with correct field values.

## Possible Strategies
1. **Evaluate section inclusion rules** for each candidate section based on the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. **Map attributes to required sections** using the reference sheet and policy guidelines.
3. **Write valid sections** using the `write_section` tool with correct field values from the work order.
4. **Submit** when all required sections are correctly written.

## Retrieved Lessons
- **multi-select-ol11-r05**: Sections are included based on explicit attributes (e.g., `cross_city_move` and `support_requested`). Section `e` (relocation) is required when `cross_city_move` is true.
- **multi-select-ol11-r15**: Sections `a`, `b`, and `f` are required when `support_requested` is true and `normally_remote` is false.
- **multi-select-ol11-r07**: Sections `a`, `b`, and `d` are required when `cross_city_move` is false and `handover_date` is specified.

## Execution Checklist
1. **Check attributes**:
   - `support_requested` is true → include section `b` (contact info).
   - `normally_remote` is false → include section `f` (access slot).
   - `cross_city_move` is false → exclude section `e` (relocation).
   - `cohort_training` is false → exclude section `c` (training).
   - `company_equipment` is false → exclude section `d` (handover).

2. **Write sections**:
   - **Section a**: Use `position` and `start_date` from the reference.
   - **Section b**: Use `contact_name` and `contact_email` from the reference.
   - **Section f**: Use `access_slot` and `referral_code` from the reference.

3. **Verify fields**:
   - Ensure all fields in the written sections match the work order's reference data exactly.
   - Avoid duplicate sections (only one copy of each required section).

4. **Submit**:
   - Call `submit()` only after all required sections are correctly written with no duplicates.

## Cautions
- Only include sections required by up to two attributes.
- Verify field values match the work order's reference data exactly.
- Avoid duplicate sections; the draft must contain exactly one copy of each required section.
- If `support_requested` is true but `cross_city_move` is false, section `e` is not required.
- If `normally_remote` is false, section `f` (access slot) is required.
- If `cohort_training` is false, section `c` (training) is not required.