# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters for new employees by evaluating section inclusion criteria based on work order flags and reference data fields.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include other sections based on flag values:
   - Section c (Training Details) if `cohort_training` is true
   - Section f (Access Slot) if `normally_remote` is true
3. Validate all field values against reference data
4. Submit the draft with submit() when all required sections are included exactly once

## Retrieved Lessons
- **onboarding-letter-section-policy**: Universal rule for section inclusion based on flag logic and reference data accuracy
- **onboarding-section-inclusion-policy**: Abstract rule for section inclusion based on flag logic
- **multi-select-ol04-r05**: Sections a and b are always required, while other sections depend on single flags (e.g., `normally_remote` triggers section f)
- **multi-select-ol04-r14**: Confirmed that sections a, b, c, and f are required when `cohort_training=true` and `normally_remote=true`

## Execution Checklist
1. **Verify mandatory sections**:
   - Write section a with `position` and `start_date` from reference
   - Write section b with `contact_name` and `contact_email` from reference

2. **Check conditional inclusions**:
   - If `cohort_training=true`, write section c with `training_session` and `training_date`
   - If `normally_remote=true`, write section f with `access_slot`

3. **Skip excluded sections**:
   - Do not include section e (Relocation Support) since `support_requested=false`
   - Do not include section d (Equipment Issuance) since `company_equipment=false`

4. **Validate field values**:
   - Confirm all fields match exactly with reference data (e.g., `access_slot="2027-02-08 11:00 UTC"`)

5. **Submit the draft**:
   - Call submit() only when all required sections are present once with correct fields

## Cautions
- Never include duplicate sections (e.g., adding section a twice will invalidate the letter)
- Field mismatches (e.g., incorrect dates) prevent task success even if all required sections are present
- Always verify the catalog's full list of sections and their dependency rules
- Current observation and environment feedback always override this skill

Current observations and environment feedback always override this skill.