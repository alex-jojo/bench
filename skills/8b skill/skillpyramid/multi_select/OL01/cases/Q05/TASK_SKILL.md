# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for a work order based on employee attributes and organizational policies.

## Possible Strategies
1. Always include section a (Appointment) as mandatory
2. Add section c (Training schedule) when cohort_training is true
3. Add section f (Remote access) when normally_remote is true
4. Exclude section e (Relocation support) when support_requested is false
5. Exclude section d (Equipment handover) when company_equipment is false

## Retrieved Lessons
- From multi-select-ol01-r06: Always include section a (Appointment) and section b (Onboarding contact) as standard
- From multi-select-ol01-r01: Evaluate conditional sections based on employee attributes
- From appointment-scheduling: Mandatory appointment scheduling for new employees

## Execution Checklist
1. Add section a (Appointment) - Required by policy
2. Add section c (Training schedule) - cohort_training is true
3. Add section f (Remote access) - normally_remote is true
4. Skip section e (Relocation support) - support_requested is false
5. Skip section d (Equipment handover) - company_equipment is false
6. Skip section b (Onboarding contact) - no policy condition requires it
7. Submit when all required sections are added

## Cautions
- Do not assume section requirements based on name alone
- Verify policy dependencies for each catalog entry
- Avoid duplicates and missing sections
- The work order flags explicitly state the five facts to use for decision making

Current observations and environment feedback always override this skill.