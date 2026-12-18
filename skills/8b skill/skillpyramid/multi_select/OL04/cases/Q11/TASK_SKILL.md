# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to relocation and remote work.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section f (Remote access) when normally_remote is true
3. Exclude sections c (Training schedule) and d (Equipment handover) when their conditions (cohort_training and company_equipment) are false
4. Never include sections x (Referral award) or y (Anniversary benefit)

## Execution Checklist
- Add section a (Appointment) - always required
- Add section b (Onboarding contact) - always required
- Add section f (Remote access) - normally_remote is true
- Verify absence of section c (Training schedule) - cohort_training is false
- Verify absence of section d (Equipment handover) - company_equipment is true (so not excluded)

## Cautions
- Policy may require sections based on combinations of factors
- Support_requested status affects relocation support requirement
- Avoid assuming section requirements based solely on name matching
- Must maintain the required order of section addition as per policy

Current observations and environment feedback always override this skill.