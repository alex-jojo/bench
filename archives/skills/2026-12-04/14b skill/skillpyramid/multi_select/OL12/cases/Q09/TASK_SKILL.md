# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding Letter Preparation based on employee attributes and company policy

## Possible Strategies
Evaluate each catalog section against the employee's attributes (cross_city_move, support_requested, etc.) using the company's inclusion policy, which ties sections to combinations of these flags. Always include sections a and b. Include relocation sections when support_requested is true. Include training sections when cohort_training is true. Include access slot section when normally_remote is true.

## Retrieved Lessons
- multi-select-ol12-r05: Cross-city move and support requested flags likely trigger relocation support sections
- multi-select-ol12-r11: Section inclusion rules depend on combinations of 2 attributes maximum
- multi-select-ol12-r18: Relocation-related sections require cross_city_move=true and support_requested=true

## Execution Checklist
1. Always include section a (position/start date) using fields from work_order.reference.position and work_order.reference.start_date
2. Always include section b (contact info) using work_order.reference.contact_name and work_order.reference.contact_email
3. Include section e (relocation contact/deadline) if support_requested is true, using work_order.reference.relocation_contact and work_order.reference.relocation_deadline
4. Include section f (access slot) if normally_remote is true, using work_order.reference.access_slot
5. Include section c (training details) if cohort_training is true, using work_order.reference.training_session and work_order.reference.training_date
6. Include section d (handover method/date) if company_equipment is true, using work_order.reference.handover_method and work_order.reference.handover_date
7. Verify all field values match work_order.reference exactly
8. Submit only when all required sections are correctly included with no duplicates

## Cautions
- Must strictly follow the 2-attribute maximum rule for section inclusion
- Duplicate sections or incorrect field values invalidate the letter
- Section f (access slot) is conditional on normally_remote, not presence of access_slot data
- Relocation sections require both cross_city_move and support_requested to be true
- Always verify field values against work_order.reference to avoid errors

Current observations and environment feedback always override this skill.