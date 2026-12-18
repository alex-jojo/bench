# Onboarding Section Selector for Company Equipment Workflows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections when company equipment is issued, using policy-based evaluation of employee attributes.

## Possible Strategies
1. Confirm mandatory "b" (Onboarding contact) for all workflows
2. Add "d" (Equipment handover) when company_equipment is true
3. Evaluate conditional sections based on other attributes

## Retrieved Lessons
- From multi-select-ol02-r02: "d" is required when company_equipment is true
- From multi-select-ol02-r09: "b" is always required regardless of attributes
- From multi-select-ol02-r04: "b" and "d" are standard requirements with equipment

## Execution Checklist
1. Add "b" (Onboarding contact) - always required
2. Add "d" (Equipment handover) - required when company_equipment is true
3. Do not add "a", "c", "e", "f", "x", or "y" based on current attribute values

## Cautions
- Do not assume requirements based on section names
- Company equipment issuance directly requires "d"
- "b" is always required regardless of other attributes
- No other sections are triggered by current attribute values

Current observations and environment feedback always override this skill.