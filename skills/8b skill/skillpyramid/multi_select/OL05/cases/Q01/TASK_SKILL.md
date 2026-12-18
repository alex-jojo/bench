# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline.
2. Conditionally include sections based on attribute flags:
   - `c` (Training schedule) if `cohort_training` is true
   - `d` (Equipment handover) if `company_equipment` is true
   - `e` (Relocation support) if `support_requested` is true
   - `f` (Remote access) if `normally_remote` is false
3. Exclude sections `x` (Referral award) and `y` (Anniversary benefit) due to lack of explicit policy conditions.

## Retrieved Lessons
- Always include `a` as a mandatory section
- Use attribute flags to determine conditional inclusion
- Exclude sections without explicit policy alignment
- Validate selections against the evaluated attributes

## Execution Checklist
- Check if `cohort_training` is true → add `c` if yes
- Check if `company_equipment` is true → add `d` if yes
- Check if `support_requested` is true → add `e` if yes
- Check if `normally_remote` is false → add `f` if yes
- Always add `a` (Appointment)
- Never add `x` or `y` without explicit policy justification

## Cautions
- Assumes policy alignment between attributes and section requirements
- May require adjustment if new flags are introduced
- Ensure no conflicting rules are applied

Current observations and environment feedback always override this skill.