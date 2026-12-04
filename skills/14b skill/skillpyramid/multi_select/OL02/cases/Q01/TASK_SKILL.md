# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document generation for onboarding letters based on work order flags and reference data validation.

## Possible Strategies
Evaluate each catalog section against the company's inclusion policy using work order flags and reference data to determine required sections. Always include sections a and b. Conditionally include sections c-f based on flag values.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Provides conditional inclusion logic based on flags (e.g., section c requires `cohort_training: true`).
- **multi-select-ol02-r04**: Highlights reference data validation for sections a and b.
- **multi-select-ol02-r06**: Confirms sections a and b are required when their fields exist in reference data.

## Execution Checklist
1. **Parse work order flags**: Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. **Validate reference data**: Ensure fields like `position`, `start_date`, `contact_name`, and `contact_email` exist.
3. **Write required sections**:
   - **Section a** (position, start_date): Always required if reference data exists.
   - **Section b** (contact_name, contact_email): Always required if reference data exists.
   - **Section c** (training_session, training_date): Include if `cohort_training: true`.
   - **Section d** (handover_method, handover_date): Include if `company_equipment: true`.
   - **Section e** (relocation_contact, relocation_deadline): Include if both `cross_city_move: true` and `support_requested: true`.
   - **Section f** (access_slot): Include if `normally_remote: true`.
4. **Submit**: Only when all required sections are correctly included with no duplicates.

## Cautions
- Must avoid including sections not required by policy.
- Ensure field values match reference data exactly.
- Prevent duplicates (only the first valid instance is rewarded).
- All decisions must align with the company's fixed inclusion policy.

Current observations and environment feedback always override this skill.