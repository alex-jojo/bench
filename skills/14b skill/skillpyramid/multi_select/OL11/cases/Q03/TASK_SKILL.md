# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the five facts using conditional logic derived from retrieved skills. Prioritize sections explicitly tied to true facts (e.g., company_equipment = true triggers "Equipment handover" (d)). Avoid sections not mandated by the facts, even if their names seem relevant.

## Retrieved Lessons
- **onboarding-section-policy-logic** provides the core framework for mapping facts to sections while avoiding name-based assumptions.
- **multi-select-ol11-r02** confirms that "Equipment handover" (d) is required when company_equipment is true.
- **multi-select-ol11-r08** highlights that sections like "Relocation support" (e) are only required when support_requested is true.

## Execution Checklist
1. **Parse employee attributes** from the work_order flags.
2. **Check each catalog entry** against policy rules:
   - Include **d** ("Equipment handover") if `company_equipment` is true.
   - Exclude all other sections since their triggering facts (`support_requested`, `normally_remote`, `cohort_training`, `cross_city_move`) are false.
3. **Add section d** using `add_section("d")`.
4. **Submit** the draft containing only section d.

## Cautions
- Do not assume sections are required based on their names (e.g., "Appointment" (a) is not mandated here).
- Only include sections explicitly tied to true facts.
- Avoid adding sections for unmentioned attributes (e.g., `cross_city_move` is false, so "Relocation support" (e) is not required).

Current observations and environment feedback always override this skill.