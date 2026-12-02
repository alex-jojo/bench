# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against inclusion rules
2. Apply section inclusion rules from reference sheet
3. Verify field values match work order data
4. Ensure no extra sections are added

## Retrieved Lessons
- Always required sections: position/start_date (a), contact_name/contact_email (b)
- Conditional inclusion: training (c) when cohort_training = true, relocation (e) when support_requested = true
- Exclusion: relocation (e) when cross_city_move = false and support_requested = false
- Access slot (f) included when employee has access slot (e.g., relocation or onboarding timing)

## Execution Checklist
1. Check cross_city_move flag (true in this case)
2. Check support_requested flag (false in this case)
3. Include always required sections (a, b)
4. Include training section (c) if cohort_training = true
5. Include access slot section (f) if normally_remote = true
6. Exclude relocation sections (d, e) when cross_city_move = true but support_requested = false
7. Verify all section fields match reference data
8. Ensure no duplicate sections
9. Submit when all required sections are correctly included

## Cautions
- Do not add extra sections beyond policy requirements
- Verify field values exactly match reference data
- Follow company's fixed policy strictly
- Policy overrides attribute-based rules when conflicting
- Current observations and environment feedback always override this skill