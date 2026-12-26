# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional-multi-select task to identify required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. Enforce universal appointment requirement (section a) unconditionally
2. Evaluate conditional requirements based on support_requested flag
3. Validate no extraneous sections are added by checking each catalog entry against facts

## Retrieved Lessons
- Universal appointment requirement (section a) is mandatory for all onboarding tasks regardless of other conditions
- Relocation support (section e) must be included when support_requested is true
- Sections d, f, c, x, y are conditionally excluded based on fact evaluations (company_equipment=false, normally_remote=false, cohort_training=false, cross_city_move=false)

## Execution Checklist
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Add section "a" (Appointment) to the draft
3. Check if support_requested is true → include section "e" (Relocation Support)
4. Exclude sections "d" (Equipment handover) because company_equipment is false
5. Exclude sections "f" (Remote access) because normally_remote is false
6. Exclude sections "c" (Training schedule) because cohort_training is false
7. Exclude sections "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to observed facts

## Cautions
- Avoid assuming section requirements based solely on name matches (e.g., "Relocation support" does not automatically trigger section e)
- Strictly follow policy dependencies for conditional sections
- Verify all facts against catalog entries independently
- Ensure no duplicate sections are added
- Confirm task completion only when draft contains exactly the required IDs

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: universal-appointment-requirement | when: the workflow needs universal-appointment-requirement | provides: Appointment (a) is universally required for all onboarding tasks regardless of other conditions]