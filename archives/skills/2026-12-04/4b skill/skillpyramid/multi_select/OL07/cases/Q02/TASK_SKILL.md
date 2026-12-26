# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes and work order flags, then submit the draft with correct fields.

## Possible Strategies
1. **Evaluate sections against attributes**: Check each section's inclusion criteria (e.g., `cohort_training`, `support_requested`) and always-required sections (a, b).
2. **Populate fields from reference data**: Use the reference data for fields in required sections.
3. **Submit once complete**: Call `submit()` after all required sections are correctly included.

## Retrieved Lessons
- **Always-required sections**: Sections a (position/start date) and b (contact info) are always included.
- **Conditional inclusion**: Section c (training) is required when `cohort_training` is true. Section e (relocation) is required when `support_requested` is true.
- **Exclusion rules**: Sections d (handover) and f (access slot) are excluded if their triggering attributes are false.

## Execution Checklist
1. **Check attributes**:
   - `cohort_training` = true → Include section c.
   - `support_requested` = false → Exclude section e.
   - `normally_remote` = false → Exclude section f.
2. **Write required sections**:
   - Section a: Use `position` and `start_date` from reference.
   - Section b: Use `contact_name` and `contact_email` from reference.
   - Section c: Use `training_session` and `training_date` from reference.
3. **Submit**: Call `submit()` after all required sections are added with correct fields.

## Cautions
- **Field accuracy**: Ensure all fields in required sections match the reference data exactly.
- **Avoid duplicates**: Do not add sections not required by attributes.
- **Policy compliance**: Follow the fixed policy for section inclusion based on attributes, not reference data alone.
- **Attribute verification**: Double-check the work order flags before including sections.

Current observations and environment feedback always override this skill.