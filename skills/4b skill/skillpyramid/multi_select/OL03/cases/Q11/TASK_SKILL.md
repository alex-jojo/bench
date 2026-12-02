# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) to determine section inclusion criteria.
2. Use reference data to populate section fields.
3. Ensure all required sections are included with correct values.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Defines rules for section inclusion based on attributes.
- **multi-select-ol03-r19**: Highlights that relocation sections (e) are required only when support_requested is true.
- **multi-select-ol03-r15**: Notes that cross_city_move true includes relocation sections (e), but this is overridden by support_requested status.

## Execution Checklist
1. **Attribute Evaluation**:
   - `cohort_training`: false → exclude section c (training).
   - `cross_city_move`: true → but `support_requested`: false → exclude section e (relocation).
   - `support_requested`: false → exclude section e (relocation).
   - `normally_remote`: true → include section f (access slot).
   - `company_equipment`: true → but no policy rule links this to section inclusion.

2. **Section Inclusion**:
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section f (Access Slot)**: Required when `normally_remote` is true.

3. **Field Population**:
   - Section a: `position` = "Project Analyst", `start_date` = "2027-03-22".
   - Section b: `contact_name` = "Sam Dale", `contact_email` = "sam.dale@example.org".
   - Section f: `access_slot` = "2027-03-22 14:00 UTC".

4. **Policy Enforcement**:
   - Include each required section exactly once.
   - Verify all fields match reference data.
   - Exclude sections not mandated by attributes.

## Cautions
- Ensure no extra sections are added.
- Verify field values match reference data.
- Avoid including sections not required by employee attributes.
- Policy overrides attribute-based rules when conflicting (e.g., cross_city_move true but support_requested false).