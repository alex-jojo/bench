# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for onboarding letters based on employee attributes and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required.
2. Include section c (training details) when `cohort_training` is true.
3. Include section e (relocation details) only if either `cross_city_move` or `support_requested` is true.
4. Include section f (access slot) when `normally_remote` is true.
5. Exclude sections d (handover) and g (benefit name) unless `company_equipment` is true or benefit-specific rules apply.

## Retrieved Lessons
- From multi-select-ol03-r02: Sections a, b, c are always required when their corresponding data exists. Section e requires either `cross_city_move` or `support_requested` to be true.
- From multi-select-ol03-r05: Section c is included when `cohort_training` is true, and section e when `support_requested` is true.
- From multi-select-ol03-r13: Sections a, b, c are rewarded when included, but task success requires all required sections to be present.

## Execution Checklist
1. Verify `position` and `start_date` exist in reference data to include section a.
2. Confirm `contact_name` and `contact_email` are present to include section b.
3. Check if `cohort_training` is true to include section c with `training_session` and `training_date`.
4. Skip section e as `cross_city_move` and `support_requested` are both false.
5. Exclude section f since `normally_remote` is false.
6. Do not include section x (referral code) as it was explicitly excluded in prior episodes.

## Cautions
- Never include sections not required by policy rules (e.g., section x).
- Ensure all field values are copied directly from the work order reference data.
- Avoid adding duplicate sections or extra sections not required by attributes.
- If `company_equipment` is true, include section d (handover method/date).

Current observations and environment feedback always override this skill.