# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding sections based on employee profile facts

## Possible Strategies
Evaluate each catalog entry against the five defined facts using company policy rules to determine required sections. Prioritize sections with explicit fact dependencies.

## Retrieved Lessons
- From multi-select-ol12-r17: Appointment (a) is universally required for new roles
- From multi-select-ol12-r09: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol12-r03: Training schedule (c) is required when cohort_training is true

## Execution Checklist
1. Add Appointment (a) - Always required for new hires
2. Add Equipment handover (d) - Required when company_equipment is true
3. Skip Training schedule (c) - Not required when cohort_training is false
4. Skip Relocation support (e) - Not required when support_requested is false
5. Skip Remote access (f) - Not required when normally_remote is false
6. Skip Referral award (x) and Anniversary benefit (y) - Not applicable when cross_city_move and support_requested are false

## Cautions
Do not assume section requirements based on name similarity; strictly follow policy rules. Verify each catalog entry independently. The policy explicitly states that section names do not guarantee applicability.

Current observations and environment feedback always override this skill.