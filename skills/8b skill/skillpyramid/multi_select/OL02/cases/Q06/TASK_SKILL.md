# Onboarding Remote Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees based on remote work attributes and policy constraints.

## Possible Strategies
1. Use the `normally_remote` flag to determine mandatory sections
2. Check policy rules for conditional requirements
3. Avoid adding sections not explicitly required by policy

## Retrieved Lessons
- When `normally_remote = true`, section "f" (Remote access) is required
- Sections "a" (Appointment) is only required if `cross_city_move = true`
- Other sections like "e" (Relocation support) require explicit requests
- "c" (Training schedule) depends on cohort training status
- "d" (Equipment handover) depends on company equipment issuance

## Execution Checklist
1. Check if `normally_remote = true` (current value: true)
2. Add section "f" (Remote access) as required by policy
3. Verify no other sections are needed (all other flags are false)
4. Submit when all required sections are added

## Cautions
- Do not assume section requirements based solely on names
- Verify all facts explicitly in policy rules
- Cross-check with catalog definitions
- Avoid adding sections not directly required by policy

Current observations and environment feedback always override this skill.