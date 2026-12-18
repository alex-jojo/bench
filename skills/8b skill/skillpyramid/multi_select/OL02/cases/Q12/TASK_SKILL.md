# Onboarding Section Selector for Remote Employees with Relocation Support

## Purpose
Determines required onboarding sections based on employee attributes, prioritizing relocation support, remote work requirements, and equipment needs.

## Possible Strategies
1. Add "a" (Appointment) and "f" (Remote access) when cross_city_move or normally_remote is true
2. Add "e" (Relocation support) when support_requested is true
3. Add "d" (Equipment handover) when company_equipment is true
4. Add "c" (Training schedule) when cohort_training is true

## Execution Checklist
- [ ] Check if cross_city_move is true → add "a"
- [ ] Check if normally_remote is true → add "f"
- [ ] Check if support_requested is true → add "e"
- [ ] Check if company_equipment is true → add "d"
- [ ] Check if cohort_training is true → add "c"

## Cautions
- Verify all sections are required by policy even if attributes suggest otherwise
- Avoid adding sections not explicitly mandated by the policy rules
- Ensure no duplicate sections are added

Current observations and environment feedback always override this skill.