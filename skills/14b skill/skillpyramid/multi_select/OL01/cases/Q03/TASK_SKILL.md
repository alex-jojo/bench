# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
1. Always include section `a` (Appointment) for all new hires
2. Include section `d` (Equipment handover) if `company_equipment` is true
3. Exclude other sections unless their specific conditions are met (e.g., `cohort_training` for `c`, `support_requested` + `cross_city_move` for `e`, etc.)

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides framework for fact-to-section mapping
- **multi-select-ol01-r18**: Confirms equipment handover (d) is required when `company_equipment` is true
- **multi-select-ol01-r01**: Demonstrates that equipment-related sections must be explicitly tied to `company_equipment` fact

## Execution Checklist
1. Add section `a` (Appointment) - Always required
2. Add section `d` (Equipment handover) - Required when `company_equipment` is true
3. Verify no other sections meet their conditional requirements:
   - `c` (Training schedule) requires `cohort_training` = true (currently false)
   - `e` (Relocation support) requires `support_requested` + `cross_city_move` = true (both false)
   - `f` (Remote access) requires `normally_remote` = true (currently false)
   - `x`/`y` (Referral/Anniversary) are policy-driven but not triggered by current facts

## Cautions
- Do not assume section requirements based on name similarity (e.g., "equipment" in profile ≠ section `d` unless explicitly confirmed by policy)
- Strictly follow policy rules even if they contradict intuitive expectations
- Verify each section independently against factual conditions before adding

Current observations and environment feedback always override this skill.