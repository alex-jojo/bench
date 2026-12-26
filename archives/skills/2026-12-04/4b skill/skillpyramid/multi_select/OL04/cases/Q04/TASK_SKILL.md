# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured approach to include/exclude onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data, ensuring compliance with policy and reference catalog requirements.

## Possible Strategies
1. **Always Required Sections**: Sections `a` (Position & Start Date) and `b` (Contact Info) are always required, as they are explicitly provided in the work order and reference data.
2. **Attribute-Driven Sections**:
   - **Cohort Training (cohort_training = true)**: Include section `c` (Training Details) with fields `training_session` and `training_date`.
   - **Company Equipment (company_equipment = true)**: Include section `d` (Handover Method/Date) with fields `handover_method` and `handover_date`.
   - **Cross-City Move (cross_city_move = false)**: Exclude section `d` as it is not required when the employee is not moving.
   - **Relocation Support (support_requested = false)**: Exclude section `e` (Relocation Details) as it is not required when support is not requested.
   - **Normally Remote (normally_remote = false)**: Exclude section `f` (Access Slot) as it is not required when the employee does not work remotely.
3. **Optional Sections**: Section `x` (Referral Code) is included if the reference data provides it, but its inclusion is unverified and may not be required based on attributes.

## Retrieved Lessons
- **Always Required Sections**: Sections `a` and `b` are always included regardless of attributes.
- **Cohort Training**: Section `c` is required when `cohort_training` is true.
- **Company Equipment**: Section `d` is required when `company_equipment` is true.
- **Relocation Support**: Section `e` is required when `support_requested` is true.
- **Normally Remote**: Section `f` is required when `normally_remote` is true.
- **Referral Code**: Section `x` is included if the reference data provides it, but its necessity is unverified.

## Execution Checklist
1. **Check Always Required Sections**:
   - Include section `a` with `position` and `start_date` from the work order.
   - Include section `b` with `contact_name` and `contact_email` from the work order.

2. **Check Attribute-Driven Sections**:
   - If `cohort_training` is true, include section `c` with `training_session` and `training_date`.
   - If `company_equipment` is true, include section `d` with `handover_method` and `handover_date`.
   - If `support_requested` is true, include section `e` with `relocation_contact` and `relocation_deadline`.
   - If `normally_remote` is true, include section `f` with `access_slot`.

3. **Check Optional Sections**:
   - Include section `x` with `referral_code` if the reference data provides it, but verify its necessity based on attributes.

4. **Validate Section Inclusion**:
   - Ensure no sections are duplicated.
   - Ensure all included sections have correct field values from the work order and reference data.
   - Exclude sections not required by attributes or reference data.

## Cautions
- **Avoid Including Unrequired Sections**: Do not include sections not mandated by attributes or reference data.
- **Verify Field Values**: Ensure all fields in included sections match the work order and reference data.
- **Unverified Sections**: Section `x` (Referral Code) may not be required and should be included only if its necessity is confirmed.
- **Policy Compliance**: Follow the policy that sections are included based on attributes and reference data, not on unverified assumptions.