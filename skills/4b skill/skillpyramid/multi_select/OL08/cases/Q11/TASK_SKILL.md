# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are added with correct field values.

## Possible Strategies
1. **Cross-City Move**: Include section `e` (relocation) when `cross_city_move` is true.
2. **Company Equipment**: Include section `d` (handover) when `company_equipment` is true.
3. **Normally Remote**: Include section `f` (access slot) when `normally_remote` is true.
4. **Universal Requirements**: Always include sections `a` (position/start date) and `b` (contact info).

## Retrieved Lessons
- **Cross-City Move (true)**: Relocation section `e` is required (relocation_contact, relocation_deadline).
- **Company Equipment (true)**: Handover section `d` is required (handover_method, handover_date).
- **Normally Remote (true)**: Access slot section `f` is required (access_slot).
- **Universal Sections**: Sections `a` and `b` are always required.

## Execution Checklist
1. **Write Section a**: Include `position` and `start_date` from reference data.
2. **Write Section b**: Include `contact_name` and `contact_email` from reference data.
3. **Write Section d**: Include `handover_method` and `handover_date` from reference data.
4. **Write Section e**: Include `relocation_contact` and `relocation_deadline` from reference data.
5. **Write Section f**: Include `access_slot` from reference data.
6. **Submit**: Ensure all required sections are included with correct fields.

## Cautions
- Only include sections when attribute combinations explicitly require them.
- Verify field values match reference data.
- Do not include sections for attributes that are false (e.g., `cohort_training` is false, so section `c` is excluded).
- Section `g` (benefits) is not required unless explicitly tied to a flag.