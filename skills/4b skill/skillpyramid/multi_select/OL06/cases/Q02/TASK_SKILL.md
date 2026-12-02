# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare the onboarding letter by including required sections based on work order flags and employee attributes.

## Possible Strategies
1. **Evaluate each section's inclusion criteria** against the work order flags and employee attributes.
2. **Map attributes to section requirements** using the policy rules.
3. **Write valid sections** with reference data.
4. **Submit the complete letter** when all required sections are included with correct fields.

## Retrieved Lessons
- **multi-select-ol06-r14**: Sections are included based on flags (e.g., `cohort_training` triggers training section if `support_requested` is true).
- **multi-select-ol06-r01**: Always-required sections (a, b) are included regardless of attributes.
- **multi-select-ol06-r16**: Sections are included based on specific flags (e.g., `cross_city_move` triggers section e, `normally_remote` triggers section f).

## Execution Checklist
1. **Check work order flags**:
   - `cohort_training`: true → section c (training) is included if `support_requested` is true.
   - `support_requested`: false → section c is excluded.
   - `cross_city_move`: false → section d (handover) is excluded.
   - `normally_remote`: false → section f (access slot) is excluded.
   - `company_equipment`: false → section g (equipment) is excluded.
   - `referral_code`: present → section x (referral code) is included.

2. **Include always-required sections**:
   - Section a (position, start date)
   - Section b (contact name, email)
   - Section x (referral code)

3. **Write sections with correct fields**:
   - Section a: position = "Office Coordinator", start_date = "2027-01-18"
   - Section b: contact_name = "Casey Moss", contact_email = "casey.moss@example.org"
   - Section x: referral_code = "REF-9686"

4. **Submit the letter** when all required sections are included with correct fields.

## Cautions
- Incorrect field values or extra sections result in zero credit.
- Always verify section inclusion against policy.
- The `benefit_name` section is not included in this case as it is not required by the policy.
- The `training_session` and `training_date` fields are part of section c, which is excluded due to `support_requested` being false.
- The `access_slot` field is part of section f, which is excluded due to `normally_remote` being false.