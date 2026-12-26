# Onboarding Letter Section Inclusion Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the onboarding letter for an employee with normally_remote: true, using the work order's attributes and reference data.

## Possible Strategies
1. Analyze employee attributes (normally_remote, cohort_training, etc.) and work order flags.
2. Apply section inclusion rules from reference sheet.
3. Write required sections using write_section tool.
4. Submit completed letter when all required sections are correctly added.

## Retrieved Lessons
- **multi-select-ol12-r15**: Section a (position/start date) is always required. Section f (access slot) is required when normally_remote is true.
- **multi-select-ol12-r01**: Sections are included if their fields align with work order attributes.
- **multi-select-ol12-r19**: Section d (handover details) is included for cross_city_move, but it's false here.
- **multi-select-ol12-r08**: Section f (access slot) is required when support_requested is true, but it's false here.

## Execution Checklist
1. **Section a (Position/Start Date)**: Include position "Design Assistant" and start_date "2027-02-15".
2. **Section b (Contact Details)**: Include contact_name "Sam Dale" and contact_email "sam.dale@example.org".
3. **Section f (Access Slot)**: Include access_slot "2027-02-15 09:30 UTC", referral_code "REF-2107", and benefit_name "museum pass".
4. **Section d (Handover Details)**: Exclude due to cross_city_move: false.
5. **Section e (Relocation Details)**: Exclude due to support_requested: false.
6. **Section c (Training)**: Exclude due to cohort_training: false.
7. **Submit** after all required sections are correctly added.

## Cautions
- Attribute values override reference data when conflicting.
- Section order doesn't affect task success.
- Only required sections should be included.
- Verify field values match reference data before submission.
- If a section is excluded, ensure it's not required by any attribute.
- Check that all required sections are included and correctly formatted.