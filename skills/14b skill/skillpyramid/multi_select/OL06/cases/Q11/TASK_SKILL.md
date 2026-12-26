# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts (company_equipment, cross_city_move, normally_remote) while ensuring universal appointment requirement is enforced

## Possible Strategies
Use policy rules to map employee facts to catalog sections, prioritizing mandatory sections and conditional dependencies

## Retrieved Lessons
- multi-select-ol06-r03: Equipment, remote access, and mandatory benefits are policy-linked
- multi-select-ol06-r01: Universal appointment requirement is foundational
- multi-select-ol06-r06: Conditional sections (d, f) are added based on employee facts

## Execution Checklist
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiated | provides: ensures Appointment (a) is included]
2. Add section "d" (Equipment handover) when company_equipment is true
3. Add section "f" (Remote access) when normally_remote is true
4. Exclude section "e" (Relocation support) unless support_requested is true
5. Exclude sections "x" (Referral award) and "y" (Anniversary benefit) as they are not fact-linked
6. Confirm no sections are added unless explicitly required by facts or policy

## Cautions
- Do not assume section requirements based solely on name matching; verify against policy rules and fact dependencies
- Ensure universal-appointment-requirement is always applied first
- Avoid including untested sections like "x" and "y" unless explicitly required by policy

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: universal-appointment-requirement | when: the workflow needs universal-appointment-requirement | provides: Appointment (a) is universally required for all onboarding tasks regardless of other conditions]