# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a document with required sections for employee onboarding based on work order flags and reference data.

## Possible Strategies
1. **Always include sections a (position/start date) and b (contact info)** – These are universally required based on all retrieved skills.
2. **Conditionally include section f (access slot)** if `normally_remote` is true, but exclude it if `normally_remote` is false.
3. **Exclude relocation sections (e)** when `support_requested` is false, even if `cross_city_move` is true.
4. **Exclude equipment-related sections (d)** when `company_equipment` is false.
5. **Exclude training-related sections (c)** when `cohort_training` is false.

## Retrieved Lessons
- **multi-select-ol12-r05**: Relocation sections are excluded when `support_requested` is false.
- **multi-select-ol12-r11**: Sections a, b, and d are conditionally required based on `company_equipment`.
- **multi-select-ol12-r18**: Sections a, b, and f are always required when their fields are present in the reference data.

## Execution Checklist
1. **Parse employee attributes** from `work_order.flags`:
   - `cross_city_move`: true
   - `cohort_training`: false
   - `company_equipment`: false
   - `support_requested`: false
   - `normally_remote`: false

2. **Map attributes to required sections**:
   - **Include section a**: Always required (position, start_date)
   - **Include section b**: Always required (contact_name, contact_email)
   - **Exclude section c**: `cohort_training` is false
   - **Exclude section d**: `company_equipment` is false
   - **Exclude section e**: `support_requested` is false
   - **Exclude section f**: `normally_remote` is false

3. **Extract fields from `work_order.reference`**:
   - Section a: position="Project Analyst", start_date="2027-02-22"
   - Section b: contact_name="Robin Hale", contact_email="robin.hale@example.org"

4. **Append sections to draft**:
   - Use `write_section("a", {"position": "Project Analyst", "start_date": "2027-02-22"})`
   - Use `write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})`

5. **Submit final draft**:
   - Use `submit()` when all required sections are correctly appended.

## Cautions
- **Must use exact field names** from the reference sheet (e.g., "position", "start_date", "contact_name", "contact_email").
- **Duplicate sections** earn zero credit; ensure only one copy of each required section is appended.
- **Incorrect field values** invalidate entire sections, even if the section ID is correct.
- **Submit only when all required sections** are complete and correct. Premature submission results in failure.
- **Relocation sections** are excluded when `support_requested` is false, even if `cross_city_move` is true.
- **Access slot sections** are excluded when `normally_remote` is false, despite the presence of `access_slot` in the reference data.

Current observations and environment feedback always override this skill.