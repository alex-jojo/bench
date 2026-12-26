# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and work order flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) to determine section inclusion criteria.
2. **Section Inclusion Rules**:
   - **Always Required**: Position/start_date (a), contact_name/contact_email (b)
   - **Conditional Inclusion**: Training (c) when cohort_training = true, access_slot/referral_code (f) when normally_remote = true
   - **Exclusion**: Relocation (e) when support_requested = false and cross_city_move = false
3. **Policy Enforcement**: Include each required section exactly once, verify all fields match reference data, exclude sections not mandated by attributes.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Section inclusion logic based on attributes.
- **multi-select-ol03-r19**: Attribute-based section rules (training, contact, access slot).
- **multi-select-ol03-r05**: Work order attribute mapping (cohort_training, normally_remote).

## Execution Checklist
1. **Check cohort_training**: If true, include section `c` (training details).
2. **Check normally_remote**: If true, include section `f` (access slot/referral code).
3. **Check support_requested and cross_city_move**: If support_requested is false and cross_city_move is false, exclude section `e` (relocation details).
4. **Verify fields**: Ensure all section fields match reference data exactly.
5. **Submit**: Call `submit()` when all required sections are correctly included.

## Cautions
- Avoid adding sections not required by policy (e.g., relocation details when support is not requested).
- Ensure field values exactly match reference data; duplicates or incorrect values result in task failure.
- Policy overrides attribute-based rules when conflicting (e.g., relocation details may be required despite cross-city move if support is requested).

Current observations and environment feedback always override this skill.