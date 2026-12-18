# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Check conditional requirements for other sections based on the employee's attributes
3. Exclude sections without explicit policy alignment

## Retrieved Lessons
- The retrieved skill establishes that `a` (Appointment) is always required
- Sections `c` (Training schedule), `d` (Equipment handover), and `e` (Relocation support) depend on specific flags
- Section `f` (Remote access) is required only when `normally_remote` is false
- Sections `x` (Referral award) and `y` (Anniversary benefit) are explicitly excluded

## Execution Checklist
- Check if `normally_remote` is true (current profile indicates it is)
- Verify all flags: `cohort_training` (false), `company_equipment` (false), `support_requested` (false), `cross_city_move` (false)
- Add section `a` (Appointment) as it's always required
- Do not add any other sections as their conditional requirements are not met
- Submit when all required sections are added

## Cautions
- Do not assume sections are required based on their names
- Follow the explicit policy conditions for each section
- Ensure no sections are added without clear policy alignment

Current observations and environment feedback always override this skill.