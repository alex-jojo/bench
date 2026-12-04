# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags and ensuring field values match reference data exactly.

## Possible Strategies
1. Parse work order flags and reference data
2. Evaluate each catalog section against inclusion policy
3. Write applicable sections with correct fields
4. Submit when all required sections are complete

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Sections a (position/start date) and b (contact details) are always required. Section c (training) is included when `cohort_training` is true. Section f (access slot) is included when `normally_remote` is true.
- **multi-select-ol02-r20**: Field values must be copied exactly from reference data. Incorrect values invalidate the letter even if sections are correctly included.

## Execution Checklist
1. **Always include**:
   - Section a: Use `position` and `start_date` from reference data
   - Section b: Use `contact_name` and `contact_email` from reference data

2. **Conditionally include**:
   - Section c: If `cohort_training` is true, use `training_session` and `training_date` from reference
   - Section f: If `normally_remote` is true, use `access_slot` from reference

3. **Exclude**:
   - Section d (handover method/date) when `company_equipment` is false
   - Section e (relocation details) when either `cross_city_move` or `support_requested` is false

4. **Validation**:
   - Confirm all field values are copied exactly from the reference data
   - Ensure no duplicate sections are present in the draft

5. **Completion**:
   - Call `submit()` when all required sections are included with correct fields

## Cautions
- Incorrect field values (e.g., wrong dates) invalidate the entire letter
- Duplicate sections (even if correct) result in task failure
- Always verify field values against the reference data before writing sections
- Do not assume sections are required unless explicitly triggered by the policy

Current observations and environment feedback always override this skill.