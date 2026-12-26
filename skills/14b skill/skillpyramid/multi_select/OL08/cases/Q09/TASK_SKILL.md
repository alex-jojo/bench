# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against policy rules using structured logic. Prioritize sections explicitly tied to observed facts (cross_city_move = true, support_requested = true) while avoiding assumptions based on section names.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Structured evaluation process confirms sections must be validated against policy rules, not intuitive expectations.
- **multi-select-ol08-r01**: Confirms appointment (a) and onboarding contact (b) are mandatory for all new hires.
- **multi-select-ol08-r12**: Equipment handover (d) is only required when company_equipment is true (not applicable here).

## Execution Checklist
1. Confirm **a (Appointment)** and **b (Onboarding contact)** are always required (standard for all new hires).
2. Check **e (Relocation support)** when both **cross_city_move** and **support_requested** are true (both apply here).
3. Exclude **c (Training schedule)** as **cohort_training** is false.
4. Exclude **d (Equipment handover)** as **company_equipment** is false.
5. Exclude **f (Remote access)**, **x (Referral award)**, and **y (Anniversary benefit)** as they are not tied to any applicable facts.

## Cautions
- Never assume section requirements based on matching keywords (e.g., "relocation" in section e does not automatically make it required).
- Always verify against explicit policy rules for each section.
- Maintain strict separation between fact evaluation and section inclusion logic.

Current observations and environment feedback always override this skill.