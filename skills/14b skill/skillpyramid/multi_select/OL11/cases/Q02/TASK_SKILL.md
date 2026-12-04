# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document generation for onboarding letters, ensuring required sections are included based on work order flags and fields are copied verbatim from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order flags to determine conditional sections:
   - Include training details if `cohort_training` is true
   - Include access slot if `normally_remote` is true or `cohort_training` is true
3. Copy field values directly from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- Mandatory sections `a` (position/start date) and `b` (contact info) are always required regardless of attributes
- Section `c` (training details) is required when `cohort_training` is true
- Section `f` (access slot) is required when `normally_remote` is true or `cohort_training` is true
- Sections `d` (equipment) and `e` (relocation) are excluded when `company_equipment` and `cross_city_move` are false respectively
- Field values must match reference data exactly (e.g., `training_session`, `training_date`, `access_slot`)

## Execution Checklist
1. Parse work order flags: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
2. Include mandatory sections:
   - Section `a` with fields `position` and `start_date` from reference
   - Section `b` with fields `contact_name` and `contact_email` from reference
3. Conditionally include sections based on flags:
   - If `cohort_training` is true, include section `c` with `training_session` and `training_date` from reference
   - If `normally_remote` is true or `cohort_training` is true, include section `f` with `access_slot` from reference
4. Exclude sections not triggered by flags:
   - Section `d` (equipment) when `company_equipment` is false
   - Section `e` (relocation) when `cross_city_move` is false
5. Validate all field values match reference data exactly
6. Ensure no duplicate sections are added to the draft
7. Call `submit()` when all required sections are included with correct fields

## Cautions
- Duplicate sections will invalidate the draft entirely
- Field values must match reference data exactly (even if section is correctly included)
- Section inclusion depends on up to two attributes per section
- Always include mandatory sections regardless of attribute values
- Current observation and environment feedback must override this skill if conflicts arise

Current observations and environment feedback always override this skill.