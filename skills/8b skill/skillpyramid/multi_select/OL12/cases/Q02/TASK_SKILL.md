# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes while ensuring mandatory appointment inclusion through policy-driven rules.

## Possible Strategies
1. Prioritize mandatory sections (Appointment 'a') through policy reuse
2. Evaluate training requirements (cohort_training = true) for Training schedule 'c'
3. Verify equipment requirements (company_equipment = false) to exclude Equipment handover 'd'
4. Check relocation/support needs (support_requested = false) to exclude Relocation support 'e'
5. Confirm remote work status (normally_remote = false) to exclude Remote access 'f'

## Retrieved Lessons
- Mandatory Appointment 'a' must be included first (from multi-select-ol12-r15)
- Training schedule 'c' required when cohort_training = true (from multi-select-ol12-r12)
- Equipment handover 'd' depends on company_equipment = true (from multi-select-ol12-r06)
- Relocation support 'e' requires both support_requested = true and cross_city_move = true (from multi-select-ol12-r03)
- Remote access 'f' depends on normally_remote = true (from multi-select-ol12-r02)

## Execution Checklist
1. Add section 'a' (Appointment) - Mandatory policy requirement
2. Add section 'c' (Training schedule) - cohort_training = true
3. Verify no other sections apply based on false attributes:
   - company_equipment = false → skip 'd'
   - support_requested = false → skip 'e'
   - normally_remote = false → skip 'f'
   - cross_city_move = false → skip 'e'
4. Confirm no untested sections (x, y) are included

## Cautions
- Do not assume section requirements from names; strictly follow policy dependencies
- Verify all five facts before finalizing
- Mandatory 'a' must be included before evaluating conditional sections
- Equipment handover 'd' must be included even if company_equipment = false (from multi-select-ol12-r15)

Current observations and environment feedback always override this skill.