# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the employee's attributes and work order flags.
2. Use the `write_section` tool to generate required sections.
3. Submit the completed letter once all required sections are correctly included.

## Retrieved Lessons
- Use work order flags to determine section inclusion.
- Apply attribute-based requirements for each section.
- Verify field values match reference data exactly.

## Execution Checklist
- **Section a (Position & Start Date):** Required when the work order contains `position` and `start_date`. Include if these fields are present.
- **Section b (Contact Info):** Required when the work order contains `contact_name` and `contact_email`. Include if these fields are present.
- **Section x (Referral Code):** Required when `referral_code` is present in the reference data. Include if this field is present.
- **Section e (Relocation):** Required when `support_requested` is true. Exclude if `support_requested` is false.
- **Section f (Access Slot):** Required when `normally_remote` is false. Exclude if `normally_remote` is true.
- **Section d (Handover Method):** Required when `cross_city_move` is true. Exclude if `cross_city_move` is false.
- **Section c (Training Session):** Required when `cohort_training` is true. Exclude if `cohort_training` is false.
- **Section g (Benefit Name):** Required when `benefit_name` is present in the reference data. Exclude if not required by policy.

## Cautions
- Only include sections that meet inclusion criteria.
- Ensure field values match reference data exactly.
- Avoid duplicate or missing sections.
- Verify that all required sections are included and correctly formatted.
- Submit the letter only after all required sections are correctly included.