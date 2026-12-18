# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Add section `c` (Training schedule) when `cohort_training` is true
3. Add section `f` (Remote access) when `normally_remote` is false
4. Validate no other sections apply based on current flag values

## Retrieved Lessons
- Use fact-based conditional logic from the retrieved skill to determine section requirements
- Exclude sections without explicit policy alignment (e.g., `x` and `y`)

## Execution Checklist
- Check `cohort_training` status: true → add `c`
- Check `normally_remote` status: false → add `f`
- Always add `a` (Appointment)
- Verify no other conditions apply (company_equipment, support_requested, cross_city_move are all false)

## Cautions
- Policy may differ from attribute names; rely strictly on documented rules
- Ensure no sections are included without clear policy alignment
- Do not add sections like `d` or `e` when their conditions are not met

Current observations and environment feedback always override this skill.