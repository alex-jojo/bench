# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Conditionally include sections based on flag values:
   - Include `f` (Remote access) when `normally_remote` is false
3. Exclude sections without explicit policy alignment

## Retrieved Lessons
- Use fact-based conditional logic to determine section requirements
- Always include `a` (Appointment) regardless of other factors
- Exclude sections like `x` (Referral award) and `y` (Anniversary benefit) without explicit policy conditions

## Execution Checklist
- Check if `normally_remote` is false → Add `f` (Remote access)
- Always add `a` (Appointment) as the first section
- Verify no other sections are required based on flag values

## Cautions
- Do not assume additional requirements beyond explicit policy conditions
- Ensure no sections are included without clear policy alignment
- The cross-city move status alone does not justify adding relocation support sections

Current observations and environment feedback always override this skill.