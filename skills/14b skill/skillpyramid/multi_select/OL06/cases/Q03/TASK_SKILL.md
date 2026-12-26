# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee profile flags while ensuring mandatory inclusion of appointment (a) and equipment handover (d) when applicable

## Possible Strategies
Use flag-based policy rules to conditionally add sections:
1. Always include appointment (a) via universal appointment requirement
2. Add equipment handover (d) when company_equipment is true
3. Exclude other sections when their corresponding flags are false

## Retrieved Lessons
- From multi-select-ol06-r03: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol06-r08: Universal appointment requirement necessitates inclusion of appointment (a)

## Execution Checklist
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Check if company_equipment is true → add section "d" (Equipment handover)
3. Verify all other flags (cohort_training, cross_city_move, support_requested, normally_remote) are false → exclude corresponding sections (c, e, f)
4. Ensure draft contains exactly ["a", "d"] in any order

## Cautions
Do not assume section requirements based solely on name matches; strictly follow flag-based policy rules. Sections like "e" (Relocation support) and "c" (Training schedule) must be excluded when their triggering flags are false.

## Reuse Plan
[reuse skill: universal-appointment-requirement | when: the workflow needs universal-appointment-requirement | provides: Appointment (a) is universally required for all onboarding tasks regardless of other conditions]