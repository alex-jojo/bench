# Onboarding Section Selection by Training and Equipment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes related to training and equipment, following the company's fixed policy.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section c (Training schedule) if cohort_training is true
3. Add section d (Equipment handover) if company_equipment is true
4. Exclude sections related to relocation or remote work (e, f, x, y) as they lack policy linkage to the provided facts

## Retrieved Lessons
- Always include sections a and b regardless of other factors
- Link section c to cohort_training flag
- Link section d to company_equipment flag
- Exclude sections not directly tied to the provided facts (cohort_training, company_equipment)

## Execution Checklist
- Check if cohort_training is true → add section c
- Check if company_equipment is true → add section d
- Always add sections a and b
- Exclude sections e, f, x, y

## Cautions
- Do not assume requirements beyond the specified facts
- Maintain exact section IDs from the catalog
- Ensure no duplicates or missing sections
- Follow the required order of section addition as per policy

Current observations and environment feedback always override this skill.