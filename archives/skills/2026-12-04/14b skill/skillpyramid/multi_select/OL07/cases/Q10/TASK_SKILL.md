# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy that determines which sections to include in an onboarding letter based on employee attributes and reference data fields.

## Possible Strategies
Evaluate each catalog section against the employee's attributes (cohort_training, cross_city_move, support_requested, company_equipment, normally_remote) using the fixed company policy. Include sections where attributes meet inclusion criteria.

## Retrieved Lessons
- onboarding-letter-section-inclusion-policy: Provides framework for attribute-based section inclusion
- multi-select-ol07-r15: Confirmed that cross_city_move=true triggers relocation section (e)
- multi-select-ol07-r04: Confirmed that support_requested=true triggers relocation section (e)
- multi-select-ol07-r17: Confirmed that company_equipment=true triggers handover section (d)
- multi-select-ol07-r01: Confirmed that cohort_training=true triggers training section (c)
- multi-select-ol07-r04: Confirmed that normally_remote=true triggers access slot section (f)

## Execution Checklist
1. Always include sections a (position/start date) and b (contact info)
2. Include section c (training details) if cohort_training=true
3. Include section d (handover method/date) if company_equipment=true
4. Include section e (relocation details) if cross_city_move=true OR support_requested=true
5. Include section f (access slot) if normally_remote=true
6. Verify all required sections are included with correct field values from reference data
7. Exclude sections not triggered by any attribute combinations
8. Submit when all required sections are complete

## Cautions
- Must strictly follow policy rules to avoid incorrect section inclusion/exclusion
- Duplicate sections or incorrect field values result in zero credit
- Section e is triggered by either cross_city_move=true OR support_requested=true
- Section d is only included when company_equipment=true
- Section f is only included when normally_remote=true

Current observations and environment feedback always override this skill.