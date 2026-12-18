# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Add section `e` (Relocation support) due to `support_requested` being true
3. Add section `f` (Remote access) because `normally_remote` is false
4. Exclude sections `x` (Referral award) and `y` (Anniversary benefit) with no policy justification

## Retrieved Lessons
- Prioritize relocation-related sections when cross-city move and support requested
- Follow explicit policy dependencies rather than attribute names
- Exclude sections without clear policy alignment

## Execution Checklist
- Check if `support_requested` is true → Add `e`
- Verify `normally_remote` is false → Add `f`
- Always include `a` (Appointment)
- Exclude `x` and `y` without explicit justification

## Cautions
- Do not assume section requirements based on attribute names
- Strictly follow policy-defined dependencies
- Ensure no conflicting rules are applied

Current observations and environment feedback always override this skill.