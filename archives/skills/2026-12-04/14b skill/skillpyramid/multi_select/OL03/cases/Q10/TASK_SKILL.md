# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for an onboarding letter based on employee attributes and company policy.

## Possible Strategies
Evaluate each catalog section against inclusion criteria using fixed rules derived from historical data. Prioritize sections that are universally required (a, b) and conditionally required (c, e) based on flags like cohort_training, cross_city_move, and support_requested.

## Retrieved Lessons
- **multi-select-ol03-r02** confirms sections a (position/start date) and b (contact info) are always required. Section c (training details) is required when `cohort_training` is true. Section e (relocation details) is required when `cross_city_move` or `support_requested` is true.
- **multi-select-ol03-r15** clarifies that section e requires both `cross_city_move` and `support_requested` to be true, which matches the current profile.
- **multi-select-ol03-r05** validates that section c is included when `cohort_training` is true, as in this case.

## Execution Checklist
1. **Write Section a** with `position` and `start_date` from reference data (always required).
2. **Write Section b** with `contact_name` and `contact_email` (always required).
3. **Write Section c** with `training_session` and `training_date` when `cohort_training` is true.
4. **Write Section e** with `relocation_contact` and `relocation_deadline` when both `cross_city_move` and `support_requested` are true.
5. **Exclude Section f** (access slot) since `normally_remote` is false.
6. **Exclude Sections d and g** (handover method, benefit name) as their inclusion conditions are unmet (`company_equipment` is false, no rule ties benefit name to current attributes).
7. **Submit** after all required sections are correctly written without duplicates.

## Cautions
- Strictly follow the company's fixed policy for section inclusion; extra or missing sections result in zero credit.
- Field values must exactly match the work order reference data (e.g., use `relocation_contact` and `relocation_deadline` from reference, not assumptions).
- Avoid untested sections (d, g) unless their inclusion conditions are explicitly met in the current work order.

Current observations and environment feedback always override this skill.