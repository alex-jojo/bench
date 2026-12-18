# Conditional Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by evaluating employee attributes against policy conditions using explicit fact-based logic.

## Possible Strategies
1. Always include section `a` (Appointment) as a mandatory baseline
2. Add `c` (Training schedule) when cohort_training is true
3. Add `d` (Equipment handover) when company_equipment is true
4. Add `e` (Relocation support) when support_requested is true and cross_city_move is true
5. Add `f` (Remote access) only when normally_remote is false

## Retrieved Lessons
- Use explicit policy conditions rather than section names to determine requirements
- Always verify fact-policy alignments before section selection
- Exclude sections without clear policy conditions (like x and y)

## Execution Checklist
- Check if `cohort_training` is true → add `c`
- Check if `company_equipment` is true → add `d`
- Check if `support_requested` and `cross_city_move` are both true → add `e`
- Check if `normally_remote` is false → add `f`
- Always add `a` (Appointment)
- Verify no duplicate sections are added

## Cautions
- Do not add sections without explicit policy conditions
- Verify all facts match their defined meanings
- Ensure no section is added more than once

Current observations and environment feedback always override this skill.