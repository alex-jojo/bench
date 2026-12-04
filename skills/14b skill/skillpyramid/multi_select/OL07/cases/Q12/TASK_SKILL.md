# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement document-generation-policy-implementation by determining required sections based on work order flags and reference data fields

## Possible Strategies
Evaluate each catalog section against the employee's attributes using the company's inclusion policy, then append required sections with correct field values

## Retrieved Lessons
- onboarding-letter-section-inclusion-policy: Provides the core logic for determining required sections based on attribute combinations
- multi-select-ol07-r17: Confirms cross-city move and company equipment are key determinants for certain sections
- multi-select-ol07-r15: Validates cross-city move triggers relocation-related sections
- multi-select-ol07-r04: Confirms support_requested and normally_remote directly influence section inclusion

## Execution Checklist
1. Always include sections a (position/start date) and b (contact info) regardless of attributes
2. Include section c (training details) if cohort_training is true
3. Include section d (handover method/date) if company_equipment is true
4. Include section e (relocation details) if cross_city_move is true OR support_requested is true
5. Include section f (access slot) if normally_remote is true
6. Extract field values from work_order.reference for each required section
7. Append sections to draft using write_section with exact field values
8. Submit final draft when all required sections are correctly included

## Cautions
- Must strictly follow the company's fixed policy for section inclusion
- Field values must be directly copied from work_order.reference without modification
- Duplicate sections or incorrect field values result in zero credit
- Cannot assume section relationships not explicitly defined in the policy
- Verify all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are correctly evaluated

Current observations and environment feedback always override this skill.