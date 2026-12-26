# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select task to identify required onboarding sections based on employee profile flags (cohort training, company equipment, etc.)

## Possible Strategies
1. Map each catalog section to factual conditions using explicit policy rules
2. Verify exclusions by checking if facts disqualify sections
3. Ensure complete selection by testing all fact-dependent sections

## Retrieved Lessons
- **multi-select-ol12-r17**: Section 'a' (Appointment) is required for new roles. Sections 'x' (Referral award) and 'y' (Anniversary benefit) are included when `cross_city_move` and `support_requested` are both true.
- **multi-select-ol12-r09**: Section 'c' (Training schedule) is required when `cohort_training` is true. Section 'd' (Equipment handover) is required when `company_equipment` is true.
- **multi-select-ol12-r03**: Sections 'c' (Training schedule) and 'd' (Equipment handover) are required when their respective flags are true. Section 'e' (Relocation support) is required when `support_requested` is true.
- **multi-select-ol12-r07**: Section 'a' (Appointment) is always required. Section 'd' (Equipment handover) is required when `company_equipment` is true. Section 'e' (Relocation support) is required when `support_requested` is true.
- **multi-select-ol12-r15**: Section 'a' (Appointment) is always required. Section 'd' (Equipment handover) is required even when `company_equipment` is false. Section 'x' (Referral award) is required when `cohort_training` is true.

## Execution Checklist
1. **Add 'a' (Appointment)** - Always required for new hires
2. **Add 'c' (Training schedule)** - Required when `cohort_training` is true
3. **Add 'd' (Equipment handover)** - Required when `company_equipment` is true
4. **Add 'x' (Referral award)** - Required when `cohort_training` is true (per r15 evidence)
5. **Exclude 'e' (Relocation support)** - Not required when `support_requested` is false
6. **Exclude 'f' (Remote access)** - Not required when `normally_remote` is false
7. **Exclude 'y' (Anniversary benefit)** - Not required when `cross_city_move` and `support_requested` are false

## Cautions
- Avoid assuming section requirements from name matches alone
- Verify all sections against policy rules and factual conditions
- Do not include sections that are not explicitly triggered by the facts
- Ensure no duplicates or missing required sections in the final draft

Current observations and environment feedback always override this skill.