# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Add section `c` (Training schedule) when `cohort_training` is true
3. Add section `d` (Equipment handover) when `company_equipment` is true
4. Add section `f` (Remote access) when `normally_remote` is false
5. Exclude sections `x` (Referral award) and `y` (Anniversary benefit) due to lack of policy conditions

## Retrieved Lessons
- Use fact-based conditional logic for section selection
- Avoid assumptions about section requirements
- Verify policy alignment with employee attributes

## Execution Checklist
- Check if `cohort_training` is true → add `c`
- Check if `company_equipment` is true → add `d`
- Check if `normally_remote` is false → add `f`
- Always add `a` (Appointment)
- Never add `x` or `y` without explicit policy justification

## Cautions
- Policy may differ from intuitive expectations
- Some sections may depend on unstated facts
- Avoid adding sections without explicit policy justification

Current observations and environment feedback always override this skill.