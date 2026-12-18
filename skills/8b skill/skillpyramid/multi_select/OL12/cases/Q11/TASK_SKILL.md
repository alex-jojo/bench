# Onboarding Sections for Remote Employees with Cross-City Move and Company Equipment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for remote employees with cross-city moves and company-provided equipment, ensuring compliance with mandatory policies.

## Possible Strategies
1. Add mandatory Appointment (a) via policy requirement
2. Include Onboarding contact (b) as always required
3. Add Equipment handover (d) due to company_equipment = true
4. Include Remote access (f) due to normally_remote = true
5. Exclude Relocation support (e) as support_requested = false

## Retrieved Lessons
- Mandatory Appointment (a) is required by policy (multi-select-ol12-r12)
- Onboarding contact (b) is always required (multi-select-ol12-r12)
- Equipment handover (d) required when company_equipment = true (multi-select-ol12-r12)
- Remote access (f) required when normally_remote = true (multi-select-ol12-r05)
- Relocation support (e) excluded due to support_requested = false (multi-select-ol12-r14)

## Execution Checklist
- Add section 'a' (Appointment) - Mandatory policy requirement
- Add section 'b' (Onboarding contact) - Always required
- Add section 'd' (Equipment handover) - company_equipment = true
- Add section 'f' (Remote access) - normally_remote = true
- Verify no duplicates or missing sections

## Cautions
- Do not add Relocation support (e) without explicit support_requested = true
- Ensure mandatory sections are added before conditional sections
- Verify all policy requirements align with current employee attributes

Current observations and environment feedback always override this skill.