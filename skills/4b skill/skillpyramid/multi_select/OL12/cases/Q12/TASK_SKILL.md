# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections are required based on employee attributes and work order flags, ensuring compliance with company policy.

## Possible Strategies
1. Analyze the employee's attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to identify required sections.
2. Map attributes to sections using catalog rules:
   - `cohort_training: true` → include section c (training session/date)
   - `company_equipment: true` → include section d (handover method/date)
   - `cross_city_move: true` → include section e (relocation contact/deadline)
   - `support_requested: true` → include section e (relocation contact/deadline)
   - `normally_remote: true` → include section f (access slot, referral code, benefit name)
3. Verify that all required sections include the correct fields from the reference data.

## Retrieved Lessons
- **multi-select-ol12-r15**: Onboarding letter inclusion rules based on attributes (training, relocation, access slot).
- **multi-select-ol12-r16**: Section inclusion rules for cross-city moves and equipment.
- **multi-select-ol12-r14**: Attribute-based section inclusion for training and support.

## Execution Checklist
1. **Check attributes**:
   - `cohort_training: true` → write section c with `training_session` and `training_date`.
   - `company_equipment: true` → write section d with `handover_method` and `handover_date`.
   - `cross_city_move: true` → write section e with `relocation_contact` and `relocation_deadline`.
   - `support_requested: true` → write section e with `relocation_contact` and `relocation_deadline`.
   - `normally_remote: true` → write section f with `access_slot`, `referral_code`, and `benefit_name`.

2. **Write sections**:
   - Section a (position/start date): use `position` and `start_date` from reference.
   - Section b (contact info): use `contact_name` and `contact_email` from reference.
   - Section c (training): use `training_session` and `training_date` from reference.
   - Section d (handover): use `handover_method` and `handover_date` from reference.
   - Section e (relocation): use `relocation_contact` and `relocation_deadline` from reference.
   - Section f (access slot): use `access_slot`, `referral_code`, and `benefit_name` from reference.

3. **Submit**:
   - Call `submit()` after all required sections are correctly written.

## Cautions
- Only include sections explicitly required by policy. For example, section e is included when `support_requested` or `cross_city_move` is true.
- Verify that all fields in written sections match the reference data exactly.
- If `normally_remote: true`, section f is included based on the presence of `access_slot` in the reference.
- Policy ambiguity: Section c (training) is included when `cohort_training` is true, even if `support_requested` is false.
- Do not include sections not required by policy, even if reference data contains fields.