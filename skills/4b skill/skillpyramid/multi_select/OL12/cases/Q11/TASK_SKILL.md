# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values from the reference data.

## Possible Strategies
1. **Always Required Sections**: Include sections `a` (position/start date) and `b` (contact details) regardless of attributes.
2. **Flag-Based Inclusion**: 
   - Include section `d` (handover method/date) if `company_equipment` is true.
   - Include section `f` (access slot/referral code/benefit) if `normally_remote` is true.
3. **Attribute-Driven Inclusion**: 
   - Include section `e` (relocation details) if `cross_city_move` is true and `support_requested` is true.
   - Exclude section `e` if `support_requested` is false, even with `cross_city_move` true.

## Retrieved Lessons
- **multi-select-ol12-r16**: Cross-city moves require section `e` and `f`. Support requested requires section `e`.
- **multi-select-ol12-r07**: Company equipment true requires section `d`. Always required sections `a` and `b` are included.
- **multi-select-ol12-r20**: Normally remote true requires section `f`.

## Execution Checklist
1. **Check Always Required Sections**:
   - Write section `a` with `position` and `start_date` from reference.
   - Write section `b` with `contact_name` and `contact_email` from reference.

2. **Check Flag-Based Inclusion**:
   - Write section `d` with `handover_method` and `handover_date` if `company_equipment` is true.
   - Write section `f` with `access_slot`, `referral_code`, and `benefit_name` if `normally_remote` is true.

3. **Check Attribute-Driven Inclusion**:
   - If `support_requested` is true, write section `e` with `relocation_contact` and `relocation_deadline`.
   - If `support_requested` is false, exclude section `e` even if `cross_city_move` is true.

## Cautions
- Verify that sections are required by at least two attributes.
- Ensure field values match the reference data exactly.
- If `support_requested` is false, section `e` is excluded despite `cross_city_move` being true.
- Always include sections `a` and `b` regardless of other flags.