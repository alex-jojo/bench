# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order attributes and reference data.

## Possible Strategies
1. **Always Required Sections**: Sections `a` (position, start_date) and `b` (contact_name, contact_email) are always included.
2. **Company Equipment**: If `company_equipment` is true, include section `d` (handover_method, handover_date).
3. **Cross-City Move**: If `cross_city_move` is true, include section `e` (relocation_contact, relocation_deadline). However, in this case, `cross_city_move` is false, so section `e` is excluded.
4. **Relocation Support**: If `support_requested` is true, include section `e`. Here, `support_requested` is false, so section `e` is excluded.
5. **Normally Remote**: If `normally_remote` is true, include section `f` (access_slot). Here, `normally_remote` is false, so section `f` is excluded.

## Retrieved Lessons
- **Always Required Sections**: Sections `a` and `b` are included regardless of attributes.
- **Company Equipment**: Section `d` is included when `company_equipment` is true.
- **Relocation Support**: Section `e` is included when `support_requested` is true.
- **Normally Remote**: Section `f` is included when `normally_remote` is true.

## Execution Checklist
1. **Check work order attributes**:
   - `company_equipment` is true → include section `d`.
   - `support_requested` is false → exclude section `e`.
   - `normally_remote` is false → exclude section `f`.
2. **Write sections**:
   - Section `a`: position = "Office Coordinator", start_date = "2027-01-25".
   - Section `b`: contact_name = "Robin Hale", contact_email = "robin.hale@example.org".
   - Section `d`: handover_method = "courier delivery", handover_date = "2027-01-22".
3. **Submit** after all required sections are correctly included.

## Cautions
- Ensure sections are only included when required by attributes.
- Verify field values match reference data.
- Avoid duplicate sections.
- If a section is excluded due to attributes, do not include it even if fields are present in the reference data.