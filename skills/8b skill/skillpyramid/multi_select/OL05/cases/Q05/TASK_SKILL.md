# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Add section `c` (Training schedule) when `cohort_training` is true
3. Exclude sections without explicit policy alignment (x, y)
4. Validate all selections against the five facts in the work order

## Retrieved Lessons
- Use fact combinations to determine section applicability
- Strictly follow policy-defined dependencies instead of assuming based on section names

## Execution Checklist
- Check if `cohort_training` is true → add `c` (Training schedule)
- Always add `a` (Appointment) as the first section
- Verify no other conditions (equipment, relocation, remote access) are triggered
- Submit when all required sections are added

## Cautions
- Do not add sections without clear policy alignment
- Ensure no duplicate sections are added
- Verify all selections match the evaluated attributes and company policies

Current observations and environment feedback always override this skill.