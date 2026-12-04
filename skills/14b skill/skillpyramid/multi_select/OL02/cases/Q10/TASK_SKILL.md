# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters with conditional section inclusion based on work order flags and exact reference data field values.

## Possible Strategies
1. Parse work order flags and reference data
2. Apply section inclusion policy using conditional logic
3. Write required sections with exact reference data fields
4. Submit when all required sections are complete

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Sections are conditionally included based on flags: a and b are always required, c when cohort_training is true, e when cross_city_move and support_requested are both true.
- **multi-select-ol02-r20**: Field values must be copied exactly from reference data, and incorrect values invalidate the letter even if sections are correctly included.

## Execution Checklist
1. **Always include**:
   - Section a (position, start_date)
   - Section b (contact_name, contact_email)

2. **Conditionally include**:
   - Section c (training_session, training_date) if `cohort_training` is true
   - Section e (relocation_contact, relocation_deadline) if both `cross_city_move` and `support_requested` are true

3. **Validation**:
   - Copy field values **exactly** from reference data
   - Avoid duplicate sections (only the first valid instance is rewarded)
   - Ensure no sections are included that do not meet policy conditions

4. **Completion**:
   - Call `submit()` when draft contains exactly one copy of every required section with all fields correctly populated

## Cautions
- Must strictly follow company's fixed section inclusion policy
- Avoid assuming section requirements beyond policy
- Verify field values directly from reference data
- Incorrect field values (e.g., wrong dates) invalidate the entire letter
- Duplicate sections (even if correct) result in task failure

Current observations and environment feedback always override this skill.