# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and include required onboarding letter sections based on employee attributes and work order flags, ensuring all fields match the reference data.

## Possible Strategies
1. **Evaluate Attributes**: Check each section's inclusion criteria against the employee's attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. **Verify Fields**: Ensure all fields in included sections match the reference data exactly.
3. **Submit Draft**: Call `submit()` once all required sections are correctly included with no duplicates or extra sections.

## Retrieved Lessons
- **Always Required Sections**: Sections `a` (Position/Start Date) and `b` (Contact Info) are always required.
- **Attribute-Based Inclusion**: 
  - `cohort_training: true` → Include section `c` (Training Session/Date).
  - `company_equipment: true` → Include section `d` (Handover Details).
- **Policy Compliance**: Only include sections explicitly required by attributes or universal rules; exclude others.

## Execution Checklist
1. **Check Attributes**:
   - `cohort_training: true` → Include section `c`.
   - `company_equipment: true` → Include section `d`.
   - `normally_remote: false` → Exclude section `f`.
   - `cross_city_move: false` and `support_requested: false` → Exclude section `e`.
2. **Write Sections**:
   - `section a`: position="Project Analyst", start_date="2027-02-01"
   - `section b`: contact_name="Alex Reed", contact_email="alex.reed@example.org"
   - `section c`: training_session="TR-7317", training_date="2027-02-04"
   - `section d`: handover_method="desk pickup", handover_date="2027-01-29"
3. **Submit**: Call `submit()` after all required sections are correctly included.

## Cautions
- **Field Accuracy**: Ensure all fields strictly match the reference data. Any discrepancy results in a failed task.
- **Section Exclusion**: Do not include sections not required by attributes (e.g., `e`, `x`, `g`).
- **Order Flexibility**: Section order does not affect validity; include sections in any order.
- **Policy Compliance**: Follow the fixed policy of including sections based on attributes, not on explicit requests (e.g., `support_requested`).

Current observations and environment feedback always override this skill.