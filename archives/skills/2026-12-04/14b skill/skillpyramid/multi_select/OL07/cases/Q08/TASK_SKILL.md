# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters based on work order flags and reference data

## Possible Strategies
Evaluate each catalog section against the work order's attributes using the company's fixed inclusion policy, prioritizing sections where support_requested=true and cross_city_move=false

## Retrieved Lessons
- onboarding-letter-section-inclusion-policy: Provides framework for evaluating section inclusion based on work order attributes
- multi-select-ol07-r09: Suggests focus on current work order flags when determining section requirements
- multi-select-ol07-r20: Confirms sections a and b are always required, and section e is included when support_requested is true
- multi-select-ol07-r04: Confirms sections a, b, e are required when support_requested is true

## Execution Checklist
1. Always include sections a (position/start date) and b (contact info) using fields from work_order.reference
2. Include section e (relocation details) when support_requested is true, using fields from work_order.reference
3. Verify that no other sections are included (cohort_training=false, company_equipment=false, normally_remote=false)
4. Use write_section for each required section with exact field values from work_order.reference
5. Call submit when all required sections are correctly appended

## Cautions
- Must ensure field values are copied directly from work_order.reference
- Avoid adding duplicate sections
- Verify section inclusion logic matches the company's fixed policy (section e is included when support_requested=true regardless of cross_city_move)
- Ensure no sections are added for attributes that are false (cohort_training, company_equipment, normally_remote)

Current observations and environment feedback always override this skill.