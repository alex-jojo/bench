# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules when no active flags are set.

## Possible Strategies
1. Add mandatory 'Appointment' section (a) as the foundational step
2. Evaluate conditional sections based on flag values (all false in this case)
3. Verify no additional sections are required due to policy exceptions

## Retrieved Lessons
- appointment-onboarding: Always include section 'a' (Appointment) as the first required step
- conditional-section-addition-based-on-employee-attributes: No sections should be added when all flags are false
- multi-select-ol09-r02: Sections 'e' (Relocation support) and 'y' (Anniversary benefit) have inconsistent policy linkage

## Execution Checklist
1. Add section "a" (Appointment) using add_section("a")
2. Verify no other sections are required based on all flags being false
3. Submit the completed selection when all required sections are added

## Cautions
- Do not assume name-based requirements for sections
- Policy may require sections independent of flag values
- Avoid adding sections with inconsistent policy linkage

Current observations and environment feedback always override this skill.