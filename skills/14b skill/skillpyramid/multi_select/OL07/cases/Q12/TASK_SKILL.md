# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog section against explicit policy rules derived from retrieved skills, checking for factual dependencies (0-2 facts per section). Prioritize sections with direct fact-based requirements over untested or contextually ambiguous ones.

## Retrieved Lessons
- **multi-select-ol07-r02**: Equipment handover (d) is required when `company_equipment` is true. Relocation support (e) is required when `support_requested` is true. Remote access (f) is required when `normally_remote` is true.
- **multi-select-ol07-r06**: Appointment (a) is required when `support_requested` and `cross_city_move` are both true. Training schedule (c) is required when `normally_remote` is true and `cohort_training` is false.
- **multi-select-ol07-r07**: Training schedule (c) is required when `cohort_training` is true. Relocation support (e) is required when `support_requested` and `cross_city_move` are both true.
- **multi-select-ol07-r14**: Equipment handover (d) may be required regardless of `company_equipment` status. Remote access (f) may be required even when `normally_remote` is false.
- **multi-select-ol07-r16**: Equipment handover (d) is required when `company_equipment` is true. Training schedule (c) is required when `cohort_training` is true.

## Execution Checklist
1. **Check `company_equipment`**: If true, add section **d** (Equipment handover).
2. **Check `support_requested`**: If true, add section **e** (Relocation support).
3. **Check `normally_remote`**: If true, add section **f** (Remote access).
4. **Check `cohort_training`**: If true, add section **c** (Training schedule).
5. **Check `support_requested` and `cross_city_move`**: If both true, add section **a** (Appointment).
6. **Verify all required sections are added**: Submit when draft contains [a, c, d, e, f] exactly once.

## Cautions
- Do not assume section requirements based solely on semantic name matches (e.g., "relocation support" ≠ `support_requested`).
- Conflicting rules exist for sections like **c** (Training schedule) and **f** (Remote access); prioritize explicit factual dependencies.
- Sections **b**, **x**, and **y** are not required under current facts but may be needed in other scenarios.
- Always verify against the company's fixed policy and available evidence.

Current observations and environment feedback always override this skill.