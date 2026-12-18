# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy rules.

## Possible Strategies
1. Add mandatory appointment section (a) through reuse reference
2. Conditionally add equipment handover (d) when company_equipment is true
3. Avoid adding sections not explicitly required by policy

## Retrieved Lessons
- appointment-onboarding (mandatory section)
- conditional-section-addition-based-on-employee-attributes (attribute-dependent sections)
- multi-select-ol09-r20 (support/requested and equipment policy)

## Execution Checklist
- Add section "a" (Appointment) as the first required step
- Add section "d" (Equipment handover) because company_equipment is true
- Do not add sections "c", "e", "f", "x", or "y" as they are not required by current policy
- Submit when all required sections are added

## Cautions
- Do not assume section requirements based on names
- Strictly follow policy dependencies
- Avoid adding sections not explicitly required by the current attribute values

Current observations and environment feedback always override this skill.