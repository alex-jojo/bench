# Onboarding Letter Section Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter with exactly the required sections based on employee attributes and work order data, ensuring all fields match the reference values.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment) to determine required sections.
2. Use the reference data to populate fields for each required section.
3. Call `write_section` for each required section with correct fields.
4. Submit the draft after all required sections are included.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Sections a (position/start_date), b (contact_name/contact_email), c (training), d (handover), and e (relocation) are required based on attribute combinations.
- **multi-select-ol03-r19**: Section c (training) is required when cohort_training is true. Section e (relocation) is required when support_requested is true.
- **multi-select-ol03-r11**: Section d (handover) is required when cross_city_move is true.
- **multi-select-ol03-r08**: Sections a, b, c, and e are always required based on attribute flags.
- **multi-select-ol03-r05**: Section d is required when cross_city_move is true, and section e is required when support_requested is true.

## Execution Checklist
1. **Attribute Evaluation**:
   - Confirm `cohort_training` is true → include section c (training).
   - Confirm `cross_city_move` is true → include section d (handover).
   - Confirm `support_requested` is true → include section e (relocation).
   - Always include sections a (position/start_date) and b (contact_name/contact_email).

2. **Section Inclusion**:
   - Write section a with fields: `position` and `start_date` from reference.
   - Write section b with fields: `contact_name` and `contact_email` from reference.
   - Write section c with fields: `training_session` and `training_date` from reference.
   - Write section d with fields: `handover_method` and `handover_date` from reference.
   - Write section e with fields: `relocation_contact` and `relocation_deadline` from reference.

3. **Validation**:
   - Ensure each section is included exactly once.
   - Verify all fields match the reference values exactly.
   - Exclude sections not mandated by attributes (e.g., section f, x).

4. **Final Step**:
   - Call `submit()` after all required sections are included.

## Cautions
- **Field Accuracy**: Ensure all fields match the reference values exactly; even a single discrepancy results in task failure.
- **Section Uniqueness**: Include each required section only once. Duplicates or omissions earn zero credit.
- **Policy Compliance**: Sections are required based on attribute combinations, not individual flags. For example, section d is required when cross_city_move is true, regardless of support_requested.
- **Excluded Sections**: Do not include sections not required by attributes (e.g., section f, x) even if their fields are present in the reference.
- **Submission**: Only call `submit()` after all required sections are correctly included. Submitting early or late is invalid.

Current observations and environment feedback always override this skill.