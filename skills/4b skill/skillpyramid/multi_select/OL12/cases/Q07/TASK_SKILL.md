# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, and submit the letter with correct sections.

## Possible Strategies
1. Evaluate each section's requirements against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Include sections that match at least one attribute and fill fields with reference data.
3. Submit the letter with correct sections once all required sections are included.

## Retrieved Lessons
- **multi-select-ol12-r20**: Section `d` (handover details) is included when `cross_city_move` is true.
- **multi-select-ol12-r19**: Section `a` (position and start date) is included when `normally_remote` is false.
- **multi-select-ol12-r08**: Section `b` (contact info) is always required.

## Execution Checklist
1. **Check `cross_city_move`**: If true, include section `d` (handover_method, handover_date).
2. **Check `normally_remote`**: If false, include section `a` (position, start_date).
3. **Check `support_requested`**: If false, exclude section `e` (relocation details).
4. **Check `company_equipment`**: If false, no section for equipment.
5. **Check `cohort_training`**: If false, exclude section `c` (training details).
6. **Check `normally_remote`**: If false, exclude section `f` (access slot, referral code, benefit name).
7. **Include section `b`** (contact_name, contact_email) always.
8. **Submit** the letter once all required sections are included with correct fields.

## Cautions
- Ensure field values match reference data.
- Avoid duplicate sections.
- Verify attribute values before inclusion.
- If a section is incorrectly included, the letter will fail.
- Always submit once all sections are correctly included.