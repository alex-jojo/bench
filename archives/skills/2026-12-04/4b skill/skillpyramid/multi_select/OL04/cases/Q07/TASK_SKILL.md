# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for including onboarding letter sections based on employee attributes and work order data, ensuring compliance with policy and reference requirements.

## Possible Strategies
1. **Always Required Sections**: 
   - Section `a` (Position & Start Date) is always required, as it contains fixed employee details.
   - Section `b` (Contact Info) is always required, containing mandatory contact details.
2. **Attribute-Driven Sections**:
   - **Cross-City Move (true)**: Section `d` (Handover Method/Date) is required, as the employee is moving between cities.
   - **Relocation Support (false)**: Section `e` (Relocation Contact/Deadline) is excluded, as relocation support is not requested.
   - **Cohort Training (false)**: Section `c` (Training Details) is excluded, as cohort training is not required.
   - **Normally Remote (false)**: Section `f` (Access Slot) is excluded, as remote work is not the default.

## Retrieved Lessons
- **Always Required**: Sections `a` and `b` are mandatory regardless of attributes.
- **Cross-City Move**: Section `d` is included when `cross_city_move` is true, even if `support_requested` is false.
- **Relocation Support**: Section `e` is excluded when `support_requested` is false, despite `cross_city_move` being true.
- **Training/Access Slot**: Sections `c` and `f` are excluded based on attribute values.

## Execution Checklist
1. **Check Attributes**:
   - `cross_city_move`: true → Include section `d`.
   - `support_requested`: false → Exclude section `e`.
   - `cohort_training`: false → Exclude section `c`.
   - `normally_remote`: false → Exclude section `f`.
2. **Include Always Required Sections**:
   - Section `a`: Position = "Project Analyst", Start Date = "2027-02-22".
   - Section `b`: Contact Name = "Robin Hale", Contact Email = "robin.hale@example.org".
3. **Include Cross-City Move Section**:
   - Section `d`: Handover Method = "desk pickup", Handover Date = "2027-02-19".
4. **Verify Fields**:
   - Ensure all fields match the work order and reference data.
   - No duplicates; each section appears exactly once.

## Cautions
- **Policy Compliance**: Always include sections `a` and `b`, exclude `c`, `e`, and `f` based on attributes.
- **Field Accuracy**: Verify all field values against the reference data to avoid errors.
- **Cross-City Move**: Section `d` is required even if `support_requested` is false, as per the policy.
- **Unresolved Cases**: Section `x` (referral_code) and `g` (benefit_name) are untested and should be excluded unless explicitly required by policy.

Current observations and environment feedback always override this skill.