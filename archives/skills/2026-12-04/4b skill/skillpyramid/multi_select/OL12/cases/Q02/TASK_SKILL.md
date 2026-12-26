# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, and generate the correct sections with reference data fields.

## Possible Strategies
1. Evaluate each section's dependency on the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. Map required sections to reference data fields.
3. Generate write_section calls for required sections.
4. Submit the letter once all required sections are correctly included.

## Retrieved Lessons
- **Section a (Position & Start Date):** Always required. Included because the employee's position and start date are explicitly provided.
- **Section b (Contact Info):** Always required. Included because contact name and email are required for onboarding.
- **Section c (Training):** Required when `cohort_training` is true. Included because `cohort_training: true`.
- **Section f (Access Slot):** Required when `normally_remote` is false. Included because `normally_remote: false`.

## Execution Checklist
1. **Section a:** Include position ("Office Coordinator") and start date ("2027-01-18").
2. **Section b:** Include contact name ("Casey Moss") and contact email ("casey.moss@example.org").
3. **Section c:** Include training session ("TR-9687") and training date ("2027-01-20").
4. **Section f:** Include access slot ("2027-01-18 14:00 UTC"), referral code ("REF-9686"), and benefit name ("book voucher").

## Cautions
- Attribute dependencies may conflict; prioritize reference data fields when attribute criteria are ambiguous.
- Ensure all required sections are included and fields are correctly populated from the reference data.
- Do not include sections that are not required by the policy or attribute criteria.