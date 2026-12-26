# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required.
2. Include section c (training details) if `cohort_training` is true.
3. Include section f (access slot) if `normally_remote` is true.
4. Exclude sections not directly tied to the employee's attributes (e.g., relocation, handover, benefits) when their triggering flags are false.

## Retrieved Lessons
- From **multi-select-ol03-r02**: Sections a, b, c, and f are required when `cohort_training` is true and `normally_remote` is true. Sections unrelated to these flags (e.g., handover, benefits) are excluded.
- From **multi-select-ol03-r15**: Section f is required when `normally_remote` is true, even if other flags are false.
- From **multi-select-ol03-r05**: Section c is included when `cohort_training` is true, and section e is excluded when `support_requested` is false.

## Execution Checklist
1. **Write Section a** with `position` and `start_date` from the work_order reference.
2. **Write Section b** with `contact_name` and `contact_email` from the work_order reference.
3. **Write Section c** with `training_session` and `training_date` from the work_order reference (only if `cohort_training` is true).
4. **Write Section f** with `access_slot` from the work_order reference (only if `normally_remote` is true).
5. **Exclude other sections** (d, e, g) as their triggering flags (`company_equipment`, `cross_city_move`, `support_requested`) are false.
6. **Submit** when all required sections are correctly written without duplicates.

## Cautions
- Never include sections not explicitly required by the policy (e.g., referral codes or benefits unless tied to specific flags).
- Duplicates or incorrect field values invalidate the entire letter.
- Ensure all fields are copied exactly from the work_order reference.

Current observations and environment feedback always override this skill.