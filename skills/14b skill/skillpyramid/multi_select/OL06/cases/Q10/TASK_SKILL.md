# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts (cohort_training, cross_city_move, support_requested, company_equipment, normally_remote) while ensuring universal appointment requirement is enforced.

## Possible Strategies
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a" (Appointment)]
2. Add section "c" (Training schedule) when `cohort_training` is true
3. Add section "e" (Relocation support) when `cross_city_move` and `support_requested` are both true
4. Add section "d" (Equipment handover) only when `company_equipment` is true
5. Exclude sections "f", "x", and "y" as they are not fact-linked in this case

## Retrieved Lessons
- From multi-select-ol06-r01: Appointment (a) is required for all onboarding tasks. Relocation support (e) is required when cross_city_move and support_requested are both true.
- From multi-select-ol06-r12: Equipment handover (d) may be required regardless of company_equipment, but this conflicts with other skills. For this task, follow explicit fact dependencies.
- From multi-select-ol06-r16: Only add sections with confirmed policy requirements. Avoid speculative inclusions based on inconclusive evidence.

## Execution Checklist
1. Confirm universal-appointment-requirement is applied first (add section "a")
2. Check if `cohort_training` is true → add section "c"
3. Check if `cross_city_move` and `support_requested` are both true → add section "e"
4. Check if `company_equipment` is true → add section "d" (not required in this case)
5. Exclude sections "f", "x", and "y" as they are unrelated to the provided facts

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "Relocation support" does not automatically imply "cross_city_move")
- Strictly follow policy rules and fact evaluations
- Avoid adding sections not explicitly justified by the facts and policy (e.g., "d" is not required here as company_equipment is false)
- Verify all section dependencies against the five defined facts and reference material

Current observations and environment feedback always override this skill.