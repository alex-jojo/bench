# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by applying rule-based logic to employee facts for cohort training and remote work profiles.

## Possible Strategies
Use rule-based engine to map employee facts to required onboarding sections, checking each catalog entry against policy conditions.

## Retrieved Lessons
- **multi-select-ol03-r02**: Rule-based selection for cohort training and remote work profiles requires verifying sections against explicit policy conditions.
- **multi-select-ol03-r07**: Provisional rule engine logic confirms sections **a** (Appointment), **b** (Onboarding contact), and **c** (Training schedule) are required when `cohort_training = true` and `normally_remote = true`.
- **multi-select-ol03-r09**: Policy mandates only sections explicitly returned by the rule engine, excluding assumptions based on section names.

## Execution Checklist
1. Confirm employee facts: `cohort_training = true`, `normally_remote = true`, `company_equipment = false`, `cross_city_move = false`, `support_requested = false`.
2. Add section **a** (Appointment) as required by policy.
3. Add section **b** (Onboarding contact) as mandatory for new hires.
4. Add section **c** (Training schedule) because `cohort_training = true`.
5. Skip sections **d** (Equipment handover) and **e** (Relocation support) since their conditions are not met.
6. Skip sections **f** (Remote access), **x** (Referral award), and **y** (Anniversary benefit) as no policy links them to current facts.
7. Submit the draft containing [a, b, c].

## Cautions
- Do not assume section requirements based on name matches (e.g., "remote" in section f).
- Only include sections explicitly mandated by policy rules.
- Verify each catalog entry independently against the five defined employee facts.

Current observations and environment feedback always override this skill.