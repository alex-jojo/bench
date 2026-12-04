# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy-implementation: Determine required sections for onboarding letters based on work order flags and reference data fields

## Possible Strategies
1. Parse work order flags and reference data
2. Apply section inclusion policy to determine required sections
3. Write each required section with correct field values
4. Submit when all required sections are correctly included

## Retrieved Lessons
- **onboarding-section-inclusion-policy**: Provides the core logic for determining required sections based on attribute combinations
- **multi-select-ol06-r20**: Contains rules for cohort training-related section inclusion
- **multi-select-ol06-r14**: Defines field-value mappings for training-related sections

## Execution Checklist
1. **Always include sections a and b** (position/start date and contact info) regardless of flags
2. **Include section c (training info)** when `cohort_training` is true
3. **Include section f (access slot)** when `normally_remote` is false
4. **Exclude section e (relocation info)** when `support_requested` is false
5. **Exclude section d (equipment info)** when `company_equipment` is false
6. **Verify field values** are copied verbatim from reference data
7. **Avoid duplicates** by writing each section exactly once
8. **Submit** only when all required sections are correctly included

## Cautions
- Must strictly follow policy rules to avoid incorrect section inclusion
- Fields must be copied verbatim from reference data
- Duplicate sections or missing required sections result in zero credit
- Section order is irrelevant but submission must occur after all sections are correctly written

Current observations and environment feedback always override this skill.