# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task to determine required sections for onboarding letters based on flag logic and reference data accuracy.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include other sections based on flag combinations:
   - Section e (Relocation Support): Include if `support_requested` AND `cross_city_move` are both true
   - Section c (Training Details): Include if `cohort_training` is true
   - Section d (Equipment Issuance): Include if `company_equipment` is true
   - Section f (Access Slot): Include if `normally_remote` is true
3. Copy fields exactly from reference data for included sections
4. Avoid duplicate sections and ensure each required section is included exactly once

## Retrieved Lessons
- Universal rule for section inclusion based on flag logic and reference data accuracy (onboarding-letter-section-policy)
- Sections a and b are always required regardless of flags (onboarding-section-inclusion-policy)
- Section e requires both `support_requested` and `cross_city_move` to be true (multi-select-ol04-r05)
- Section d is included when `company_equipment` is true (multi-select-ol04-r05)
- Section f is included when `normally_remote` is true (multi-select-ol04-r05)

## Execution Checklist
1. Parse work_order flags: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
2. Validate reference data contains required fields for all potential sections
3. Write section a (Position/Start Date) with fields from reference data
4. Write section b (Contact Info) with fields from reference data
5. If `support_requested` AND `cross_city_move` are true, write section e (Relocation Support) with fields from reference data
6. If `cohort_training` is true, write section c (Training Details) with fields from reference data
7. If `company_equipment` is true, write section d (Equipment Issuance) with fields from reference data
8. If `normally_remote` is true, write section f (Access Slot) with fields from reference data
9. Confirm draft contains exactly one copy of every required section with correct field values
10. Submit when all required sections are correctly included

## Cautions
- Must strictly follow policy rules to avoid extra sections or field errors
- Cross-check reference data validity before writing sections
- Duplicate sections invalidate the letter even if fields are correct
- Missing required sections prevent success regardless of other correct inclusions
- Field mismatches (e.g., incorrect dates) prevent task success even if all required sections are present
- Unconditional sections a and b must always be included regardless of flag states

Current observations and environment feedback always override this skill.