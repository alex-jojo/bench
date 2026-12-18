# Onboarding Section Selection for OL09 R06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections when the employee is normally remote, following conditional rules and policy dependencies.

## Possible Strategies
1. Always add "a" (Appointment) as the foundational step
2. Add "f" (Remote access) when normally_remote is true
3. Automatically include "y" (Anniversary benefit) for all new hires
4. Exclude sections not explicitly required by policy

## Retrieved Lessons
- **Mandatory Section**: "a" (Appointment) is always required for onboarding
- **Remote Work Policy**: "f" (Remote access) is required when normally_remote is true
- **Automatic Benefit**: "y" (Anniversary benefit) is automatically added for all new hires
- **Conditional Exclusions**: Sections "c" (Training schedule), "d" (Equipment handover), "e" (Relocation support), and "x" (Referral award) are excluded based on policy exceptions

## Execution Checklist
1. Add section "a" (Appointment) - Mandatory for all onboarding
2. Check if normally_remote is true (it is) - Add section "f" (Remote access)
3. Automatically add section "y" (Anniversary benefit) - Policy requires this for all new hires
4. Verify no other sections are required based on current facts

## Cautions
- Do not add sections not explicitly required by policy
- "y" (Anniversary benefit) is always included regardless of other attributes
- "f" (Remote access) is required for normally_remote employees
- "a" (Appointment) must always be included first

Current observations and environment feedback always override this skill.