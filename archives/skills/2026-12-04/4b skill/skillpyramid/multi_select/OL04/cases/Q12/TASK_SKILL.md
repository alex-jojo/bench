# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for evaluating employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) and reference data to include/exclude onboarding letter sections, ensuring compliance with policy and reference catalog requirements.

## Possible Strategies
1. **Always Required Sections**: 
   - Section `a` (Position & Start Date) and Section `b` (Contact Info) are always required.
2. **Attribute-Driven Inclusion**:
   - **Cohort Training (true)**: Include Section `c` (Training) with `training_session` and `training_date`.
   - **Cross-City Move (true)**: Include Section `d` (Handover Method/Date) with `handover_method` and `handover_date`.
   - **Support Requested (true)**: Include Section `e` (Relocation) with `relocation_contact` and `relocation_deadline`.
   - **Normally Remote (true)**: Include Section `f` (Access Slot) with `access_slot`.
   - **Referral Code (true)**: Include Section `x` (Referral Code) with `referral_code`.
3. **Exclusion Rules**:
   - Exclude Section `d` (Handover Method/Date) if `company_equipment` is false, but include it if `cross_city_move` is true (as per current profile).

## Retrieved Lessons
- **multi-select-ol04-r08**: Always include sections `a`, `b`, `c`, `e`, and `f` based on attributes.
- **multi-select-ol04-r14**: Include Section `d` (Handover Method/Date) when `cross_city_move` is true, despite `company_equipment` being true.
- **multi-select-ol04-r20**: Include Section `x` (Referral Code) when `support_requested` is true.

## Execution Checklist
1. **Section `a` (Position & Start Date)**:
   - Include with `position`: "Project Analyst", `start_date`: "2027-03-29".
2. **Section `b` (Contact Info)**:
   - Include with `contact_name`: "Robin Hale", `contact_email`: "robin.hale@example.org".
3. **Section `c` (Training)**:
   - Include with `training_session`: "TR-6964", `training_date`: "2027-03-30".
4. **Section `d` (Handover Method/Date)**:
   - Include with `handover_method`: "courier delivery", `handover_date`: "2027-03-29".
5. **Section `e` (Relocation)**:
   - Include with `relocation_contact`: "Jo Vale", `relocation_deadline`: "2027-04-05".
6. **Section `f` (Access Slot)**:
   - Include with `access_slot`: "2027-03-29 14:00 UTC".
7. **Section `x` (Referral Code)**:
   - Include with `referral_code`: "REF-3703".

## Cautions
- **Attribute Conflicts**: If `company_equipment` is true but `cross_city_move` is true, Section `d` must be included.
- **Field Accuracy**: Ensure all fields match the reference data exactly (e.g., `handover_date` must be "2027-03-29").
- **Policy Compliance**: Only include sections explicitly required by attributes or reference data. Exclude sections not mandated by policy.
- **Task Success**: Submit only after all required sections are included with correct fields. A missing or incorrect section will result in `task_success`: false.