# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to relocation and remote work.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section e (Relocation support) if support_requested is true
3. Add section f (Remote access) if normally_remote is true
4. Exclude sections c (Training schedule) and d (Equipment handover) when their respective conditions (cohort_training and company_equipment) are false
5. Never include sections x (Referral award) or y (Anniversary benefit)

## Execution Checklist
- Add section a (Appointment) - Always required
- Add section b (Onboarding contact) - Always required
- Check if support_requested is true → Add section e (Relocation support)
- Check if normally_remote is true → Add section f (Remote access)
- Check if cohort_training is true → Include section c (Training schedule)
- Check if company_equipment is true → Include section d (Equipment handover)
- Exclude sections x and y in all cases

## Cautions
- Follow explicit policy linkage between facts and sections
- Exclude sections when their conditions are false
- Maintain required order of section addition
- Do not include sections without direct policy justification

Current observations and environment feedback always override this skill.