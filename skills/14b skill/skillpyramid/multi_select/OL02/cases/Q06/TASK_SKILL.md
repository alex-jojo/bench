# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections to include in onboarding letters based on work order flags and ensure field values match reference data exactly.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact details) as they are required in all cases.
2. Include section f (access slot) when `normally_remote` is true.
3. Exclude sections c (training), d (handover), and e (relocation) based on current flags (cohort_training: false, company_equipment: false, cross_city_move: false, support_requested: false).
4. Validate all field values against reference data to ensure accuracy.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Conditional inclusion logic based on work order flags and reference data validation.
- **multi-select-ol02-r01**: Section f (access slot) is required when `normally_remote` is true, even if `cross_city_move` is false.
- **multi-select-ol02-r02**: Sections a and b are always required regardless of other flags.

## Execution Checklist
1. **Parse work order flags**: Confirm `normally_remote` is true.
2. **Include required sections**:
   - Write section a with `position` and `start_date` from reference data.
   - Write section b with `contact_name` and `contact_email` from reference data.
   - Write section f with `access_slot` from reference data.
3. **Exclude conditional sections**:
   - Skip section c (training) as `cohort_training` is false.
   - Skip section d (handover) as `company_equipment` is false.
   - Skip section e (relocation) as both `cross_city_move` and `support_requested` are false.
4. **Validate field values**: Ensure all fields in sections a, b, and f match the reference data exactly.
5. **Submit draft**: Call `submit()` after writing sections a, b, and f with correct fields.

## Cautions
- Must strictly follow policy rules for section inclusion; incorrect field values from reference data will invalidate the letter even with correct section IDs.
- Cannot assume section existence beyond catalog definitions.
- Must avoid duplicate sections which earn zero credit.
- Ensure no sections are included unless explicitly required by the policy and reference data.

Current observations and environment feedback always override this skill.