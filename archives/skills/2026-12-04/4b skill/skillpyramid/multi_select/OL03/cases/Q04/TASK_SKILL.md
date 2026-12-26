# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding letter preparation based on employee attributes and policy constraints.

## Possible Strategies
1. Evaluate employee attributes against catalog inclusion rules.
2. Map attributes to required sections (a, b, c, f).
3. Generate sections with correct field values using the work order data.
4. Submit completed letter.

## Retrieved Lessons
- **Section a (Position/Start Date)**: Always required.
- **Section b (Contact Info)**: Always required.
- **Section c (Training)**: Required if `cohort_training` is true.
- **Section f (Access Slot)**: Included when the employee has an access slot (e.g., relocation or onboarding timing).

## Execution Checklist
1. **Attribute Evaluation**:
   - `cohort_training`: true → include section c.
   - `company_equipment`: true → no direct requirement, but included if applicable.
   - `cross_city_move`: false → exclude relocation sections.
   - `support_requested`: false → exclude relocation sections.
   - `normally_remote`: false → include access slot (f).

2. **Section Inclusion**:
   - **Section a**: Always required.
   - **Section b**: Always required.
   - **Section c**: Required due to `cohort_training` = true.
   - **Section f**: Included due to `access_slot` in the work order.

3. **Field Validation**:
   - Section a: `position` = "Project Analyst", `start_date` = "2027-02-01".
   - Section b: `contact_name` = "Alex Reed", `contact_email` = "alex.reed@example.org".
   - Section c: `training_session` = "TR-7317", `training_date` = "2027-02-04".
   - Section f: `access_slot` = "2027-02-01 14:00 UTC".

4. **Policy Enforcement**:
   - Include each required section exactly once.
   - Verify all fields match reference values.
   - Exclude sections not mandated by attributes.

## Cautions
- Incorrect field values or extra sections will fail the letter.
- Must verify all sections are required by policy and correctly populated.
- Section e (relocation) is excluded due to `support_requested` = false.
- Duplicate sections (e.g., section a) will result in zero credit.