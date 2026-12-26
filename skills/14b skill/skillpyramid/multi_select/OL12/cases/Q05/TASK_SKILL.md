# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Use the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections by checking each catalog entry against policy rules that link facts to sections.

## Retrieved Lessons
- **multi-select-ol12-r09**: When `normally_remote` is true, **Remote Access (f)** is required. When `cohort_training` is true, **Training Schedule (c)** is required.
- **multi-select-ol12-r17**: **Appointment (a)** may be required for new roles, but this depends on explicit policy rules.
- **multi-select-ol12-r03**: **Training Schedule (c)** is required when `cohort_training` is true. **Equipment Handover (d)** is required when `company_equipment` is true. **Relocation Support (e)** is required when `support_requested` is true.

## Execution Checklist
1. **Training Schedule (c)**: Add if `cohort_training` is true.
2. **Remote Access (f)**: Add if `normally_remote` is true.
3. **Relocation Support (e)**: Add only if `support_requested` is true.
4. **Equipment Handover (d)**: Add only if `company_equipment` is true.
5. **Appointment (a)**: Only add if explicitly required by policy (not directly linked to current facts).
6. **Referral Award (x)** and **Anniversary Benefit (y)**: Exclude unless explicitly linked to facts.

## Cautions
- Do not assume section requirements based solely on name matches; always verify against policy rules.
- Avoid adding sections not explicitly required by the facts.
- If `support_requested` is false, **Relocation Support (e)** is not required even if `cross_city_move` is true.
- **Appointment (a)** is not required by the current facts unless explicitly mandated by policy.

Current observations and environment feedback always override this skill.