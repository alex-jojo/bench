# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by applying policy rules to employee facts for work orders with no active flags.

## Possible Strategies
Use boolean facts to determine required catalog entries through conditional checks against fixed policy rules. Always include mandatory sections a (Appointment) and b (Onboarding contact) as they are required for all new hires regardless of flags.

## Retrieved Lessons
- multi-select-ol03-r02: Rule-based section selection framework requiring mandatory sections a and b
- multi-select-ol03-r07: Provisional rule engine implementation showing b is always included
- multi-select-ol03-r12: Catalog entry validation approach emphasizing policy-based decisions

## Execution Checklist
1. Verify all employee facts are false (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Confirm mandatory sections a (Appointment) and b (Onboarding contact) are always required
3. Check that no other sections (c, d, e, f, x, y) are conditionally required based on false flags
4. Add sections a and b to draft using add_section()
5. Submit when draft contains exactly [a, b]

## Cautions
Do not assume section requirements based on name similarity. All decisions must be based on explicit fact checks against catalog entries. No sections should be added without clear policy justification.

Current observations and environment feedback always override this skill.