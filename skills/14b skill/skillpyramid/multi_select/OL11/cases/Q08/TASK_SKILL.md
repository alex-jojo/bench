# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against policy rules using employee attributes, prioritizing sections directly tied to requested support and equipment needs. Use the following rules:
- **Relocation support (e)** is required when `support_requested` is true.
- **Remote access (f)** is required when `normally_remote` is true.
- **Training schedule (c)** is excluded when `cohort_training` is false.
- **Equipment handover (d)** is excluded when `company_equipment` is false.

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides core logic for evaluating section requirements against policy rules.
- **multi-select-ol11-r08**: Suggests provisional selection patterns for onboarding sections, emphasizing fact-based triggers.

## Execution Checklist
1. Check if `support_requested` is true. If yes, add section **e** ("Relocation support").
2. Check if `normally_remote` is true. If yes, add section **f** ("Remote access").
3. Check if `cohort_training` is false. If yes, exclude section **c** ("Training schedule").
4. Check if `company_equipment` is false. If yes, exclude section **d** ("Equipment handover").
5. Avoid adding sections not explicitly mandated by the facts (e.g., **a**, **b**, **x**, **y**).

## Cautions
- Do not assume section requirements based solely on name matches; always verify against policy rules.
- Ensure no duplicate sections are added.
- Validate all fact dependencies before final submission.

Current observations and environment feedback always override this skill.