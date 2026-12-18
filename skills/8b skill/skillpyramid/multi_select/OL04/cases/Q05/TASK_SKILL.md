# Onboarding Section Selection by Training and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes related to training and remote work, following fixed policy dependencies.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section f (Remote access) if normally_remote is true
3. Add section c (Training schedule) if cohort_training is true
4. Exclude sections d (Equipment handover) when company_equipment is false
5. Never include sections x (Referral award) or y (Anniversary benefit)

## Retrieved Lessons
- Prioritize foundational sections a and b in all cases
- Link remote work status (normally_remote) directly to section f
- Connect training requirements (cohort_training) to section c
- Exclude equipment-related sections when company_equipment is false
- Maintain strict policy linkage between facts and sections

## Execution Checklist
- Check if normally_remote is true → add section f
- Check if cohort_training is true → add section c
- Always add sections a and b
- Skip section d if company_equipment is false
- Never add sections x or y

## Cautions
- Do not assume requirements based on section names
- Verify policy dependencies for each fact
- Maintain required order of section addition
- Avoid adding sections not explicitly required by policy
- Ensure no duplicates or missing elements in the final draft

Current observations and environment feedback always override this skill.