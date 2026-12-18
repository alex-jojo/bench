# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes against policy-defined dependencies in the catalog.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Check policy dependencies for each catalog entry against the work order facts
3. Add sections only when policy conditions are explicitly met

## Retrieved Lessons
- Use fact-based conditional logic from the retrieved skill
- Exclude sections without explicit policy alignment (x, y)
- Follow the workflow from the retrieved skill's verification steps

## Execution Checklist
- Add section `a` (Appointment) - always required
- Add section `d` (Equipment handover) - company_equipment is true
- Do not add section `e` (Relocation support) - support_requested is false despite cross_city_move being true
- Do not add section `f` (Remote access) - normally_remote is true
- Do not add sections `c`, `x`, or `y` - no policy conditions apply

## Cautions
- Never assume direct fact-name matches
- Only include sections with explicit policy triggers
- Validate against the full policy rules in the work order

Current observations and environment feedback always override this skill.