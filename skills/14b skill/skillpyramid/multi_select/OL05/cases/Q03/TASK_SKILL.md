# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on company policy and employee facts

## Possible Strategies
Use company_equipment flag to determine required sections, checking catalog entries against policy rules

## Retrieved Lessons
- From multi-select-ol05-r20: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol05-r03: Equipment handover (d) is required if company_equipment = true
- From multi-select-ol05-r15: Sections may be universally required even when not directly tied to facts

## Execution Checklist
1. Parse work_order flags for company_equipment status
2. Check if company_equipment = true (current case: true)
3. Add section d (Equipment handover) as required by policy
4. Verify no other sections are conditionally required based on available facts
5. Avoid adding sections not explicitly tied to policy rules (e.g., a, b, c, e, f, x, y)

## Cautions
Do not assume section requirements based solely on name matches; always verify against policy rules. The inclusion of sections like a, b, c, x, y in some examples may reflect universal requirements not explicitly tied to the current facts. Strictly follow policy rules for conditional sections. 

Current observations and environment feedback always override this skill.