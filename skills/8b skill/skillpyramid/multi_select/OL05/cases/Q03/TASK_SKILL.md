# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Check policy dependencies for each section against the work order facts
3. Add sections based on fact-policy alignment without assuming requirements from section names

## Retrieved Lessons
- Section `d` (Equipment handover) is required when `company_equipment` is true
- Section `f` (Remote access) is required when `normally_remote` is false
- Section `a` (Appointment) is always required
- Sections `x` and `y` are excluded due to lack of policy conditions

## Execution Checklist
- Check if `company_equipment` is true → add `d`
- Check if `normally_remote` is false → add `f`
- Always add `a` (Appointment)
- Verify no other sections meet policy criteria
- Submit when all required sections are added

## Cautions
- Do not add sections without explicit policy alignment
- Verify fact-policy dependencies before adding sections
- Ensure no duplicate sections are added

Current observations and environment feedback always override this skill.