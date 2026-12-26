# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Follow the policy rules mapping employee facts to catalog sections, prioritizing support_requested flag and validating against other employee facts.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides framework for mapping facts to sections, including always including section a (Appointment) and conditional inclusions based on specific flags.
- **multi-select-ol01-r20**: Highlights the need to include sections based on onboarding facts, with conditional inclusions for sections like e (Relocation support) when both support_requested and cross_city_move are true.
- **multi-select-ol01-r18**: Emphasizes that section e (Relocation support) is required when support_requested is true, but only if cross_city_move is also true.

## Execution Checklist
1. **Always include** section a (Appointment) for all new hires.
2. **Check cohort_training**: Include section c (Training schedule) if true (not applicable here).
3. **Check normally_remote**: Include section f (Remote access) if true (not applicable here).
4. **Check company_equipment**: Include section d (Equipment handover) if true (not applicable here).
5. **Check support_requested and cross_city_move**: Include section e (Relocation support) if both are true (only support_requested is true here, so exclude e).
6. **Include sections x (Referral award) and y (Anniversary benefit)** based on company-wide policy (not directly tied to specific attributes; no evidence for inclusion here).

## Cautions
- Do not assume section requirements based solely on section names.
- Follow policy rules strictly even if they contradict intuitive expectations.
- Treat sections x and y as policy-driven inclusions rather than attribute-dependent unless explicitly stated.

Current observations and environment feedback always override this skill.