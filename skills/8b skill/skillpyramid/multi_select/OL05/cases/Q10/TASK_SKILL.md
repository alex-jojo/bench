# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include `a` (Appointment) as a mandatory baseline.
2. Conditionally include:
   - `c` (Training schedule) if `cohort_training` is true
   - `e` (Relocation support) if `support_requested` is true
   - `f` (Remote access) if `normally_remote` is false
3. Exclude `x` (Referral award) and `y` (Anniversary benefit) due to lack of explicit policy conditions.

## Retrieved Lessons
- Use fact-based conditional logic to select sections, excluding those without explicit policy alignment.
- Validate policy alignment for each potential section.
- Ensure no conflicting rules are applied.

## Execution Checklist
- Check if `cohort_training` is true → Add `c`
- Check if `support_requested` is true → Add `e`
- Check if `normally_remote` is false → Add `f`
- Always add `a` (Appointment)
- Exclude `x` and `y` unless explicitly justified

## Cautions
- Assume policy may differ from naming conventions
- Verify each section's dependency independently
- Do not include sections without clear policy alignment

Current observations and environment feedback always override this skill.