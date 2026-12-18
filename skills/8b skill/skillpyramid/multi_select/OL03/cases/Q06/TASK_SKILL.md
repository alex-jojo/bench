# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required onboarding sections based on employee attributes and policy rules, ensuring mandatory sections are included and conditional sections are added appropriately.

## Possible Strategies
1. Always include the mandatory appointment section (a)
2. Add remote access section (f) when normally_remote is true
3. Check other conditions for additional sections

## Retrieved Lessons
- The mandatory appointment section (a) is always required
- Remote access section (f) is required for normally remote employees
- Other sections depend on specific attribute values that are not met in this case

## Execution Checklist
1. Add section "a" (Appointment) - mandatory requirement
2. Add section "f" (Remote access) - required for normally remote employees
3. Verify no other sections are needed based on attribute values

## Cautions
- Do not add sections not explicitly mandated by policy
- Verify each catalog entry independently against policy rules
- The mandatory appointment section must always be included

Current observations and environment feedback always override this skill.