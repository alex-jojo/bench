# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Section Inclusion Decision for Onboarding Letters

## Possible Strategies
Evaluate each catalog section against the employee's attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using company policy rules to determine inclusion. Always required sections include position/start date (a), contact info (b), and handover details (d). Conditional sections depend on attribute combinations.

## Retrieved Lessons
- Always include sections `a`, `b`, and `d` regardless of attributes (multi-select-ol01-r01)
- Section `f` (access slot) is required when `normally_remote` is true (multi-select-ol01-r02)
- Section `e` (relocation details) is required when both `cross_city_move` and `support_requested` are true (multi-select-ol01-r12)
- Verify field values exactly against work_order.reference (multi-select-ol01-r20)

## Execution Checklist
1. Write section `a` with fields: position, start_date
2. Write section `b` with fields: contact_name, contact_email
3. Write section `d` with fields: handover_method, handover_date
4. Submit when all required sections are correctly included

## Cautions
- Must use work_order.reference values for fields, not assumptions
- Avoid duplicate sections which invalidate the letter
- Section inclusion depends on exact attribute combinations
- Field values must match reference data exactly
- Do not include sections for attributes not met (e.g., no relocation section when cross_city_move is false)

Current observations and environment feedback always override this skill.