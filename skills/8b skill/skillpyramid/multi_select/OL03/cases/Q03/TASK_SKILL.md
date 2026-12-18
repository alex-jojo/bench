# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## Possible Strategies
1. Always include the mandatory appointment section 'a' through reuse of appointment-requirement
2. Add section 'd' (Equipment handover) when company_equipment is true
3. Add section 'b' (Onboarding contact) when cross_city_move or support_requested is true
4. Add section 'e' (Relocation support) when support_requested is true
5. Add section 'f' (Remote access) when normally_remote is true

## Retrieved Lessons
- onboarding-section-selector: Mandatory appointment section 'a' is always required
- multi-select-ol03-r14: Equipment handover 'd' is required when company_equipment is true
- multi-select-ol03-r20: Conditional sections depend on specific attribute values

## Execution Checklist
- [ ] Add section 'a' (Appointment) - Mandatory for all onboarding
- [ ] Add section 'd' (Equipment handover) - company_equipment is true
- [ ] Do not add sections 'b', 'e', or 'f' - cross_city_move, support_requested, and normally_remote are all false

## Cautions
- Do not assume section requirements based on names; strictly follow policy dependencies
- The current profile indicates company_equipment is true, which triggers equipment handover section 'd'
- Ensure no sections are added outside defined conditions

Current observations and environment feedback always override this skill.