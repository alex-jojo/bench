# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select for onboarding work orders based on employee facts

## Possible Strategies
1. Map each catalog section to its policy dependencies
2. Validate against the five defined facts
3. Add one section ID per turn using add_section()

## Retrieved Lessons
- From multi-select-ol04-r19: Relocation support (e) is required when cross_city_move is true, regardless of support_requested. Training schedule (c) is required when cohort_training is true.
- From multi-select-ol04-r15: Appointment (a) and Onboarding contact (b) are required for onboarding tasks. Equipment handover (d) is excluded when company_equipment is false.

## Execution Checklist
1. **Add "a" (Appointment)** - Always required for onboarding tasks
2. **Add "b" (Onboarding contact)** - Required by policy for new hires
3. **Add "c" (Training schedule)** - Required when cohort_training is true
4. **Add "e" (Relocation support)** - Required when cross_city_move is true
5. **Exclude "d" (Equipment handover)** - company_equipment is false
6. **Exclude "f" (Remote access)** - normally_remote is false
7. **Exclude "x" and "y"** - No referral/anniversary context

## Cautions
- Do not assume section requirements based on name alone
- Verify each section against the policy rules
- Ensure no duplicate entries in the draft
- Submit only when all required sections are included exactly once

Current observations and environment feedback always override this skill.