# Onboarding Section Selection for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for remote employees based on their attributes and organizational policies.

## Possible Strategies
1. Always include section "a" (Appointment) as a mandatory first step.
2. Add section "f" (Remote access) if the employee is normally remote.
3. Include section "e" (Relocation support) when cross_city_move is false despite support_requested being false (per policy rules).
4. Exclude sections not required by the current employee attributes.

## Retrieved Lessons
- **multi-select-ol01-r01**: Always include "a" (Appointment) and evaluate other sections based on attributes.
- **multi-select-ol01-r05**: Add "f" (Remote access) if normally_remote is true.
- **multi-select-ol01-r01**: Include "e" (Relocation support) when cross_city_move is false, regardless of support_requested status.

## Execution Checklist
1. **Check "a" (Appointment)**: Always required. Use `add_section("a")`.
2. **Check "f" (Remote access)**: Required if normally_remote is true. Use `add_section("f")`.
3. **Check "e" (Relocation support)**: Required if cross_city_move is false (even if support_requested is false). Use `add_section("e")`.

## Cautions
- Policy may require sections counterintuitive to their names; always verify dependencies between facts and catalog entries.
- Ensure no duplicates or missing sections. Submit only when all required sections are added exactly once.
- Relocation support ("e") is included based on policy rules, even if support_requested is false.

Current observations and environment feedback always override this skill.