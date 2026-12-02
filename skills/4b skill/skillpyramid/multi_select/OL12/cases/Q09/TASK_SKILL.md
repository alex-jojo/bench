# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding letter sections based on employee profile flags and work order data, ensuring all fields match reference values.

## Possible Strategies
1. Include always-required sections `a` (position, start date) and `b` (contact details)
2. Add section `d` (handover details) for cross-city moves
3. Include section `e` (relocation details) when support is requested
4. Exclude sections not mandated by policy or reference data

## Retrieved Lessons
- **Flag-based inclusion**: `cross_city_move: true` → section `d`; `support_requested: true` → section `e`
- **Always required**: sections `a` and `b` are consistently included
- **Field validation**: match reference data exactly (e.g., `handover_method` and `relocation_contact`)

## Execution Checklist
1. Write section `a` with position and start date from reference
2. Write section `b` with contact name and email from reference
3. Write section `d` with handover method and date from reference
4. Write section `e` with relocation contact and deadline from reference
5. Submit when all required sections are correctly included

## Cautions
- Avoid adding sections not required by policy (e.g., training section `c` when `cohort_training: false`)
- Ensure field values match reference data exactly (e.g., `access_slot` is only included if `normally_remote: true`)
- Do not include sections for company equipment when `company_equipment: false`
- Verify that all required sections are present and correctly formatted before submission