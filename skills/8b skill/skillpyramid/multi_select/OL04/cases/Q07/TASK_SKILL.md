# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to relocation and remote work conditions

## Possible Strategies
1. Always add foundational sections a (Appointment) and b (Onboarding contact)
2. Add relocation support (e) only when support_requested is true
3. Add remote access (f) only when normally_remote is true
4. Exclude training schedule (c) when cohort_training is false
5. Exclude equipment handover (d) when company_equipment is false
6. Never include referral award (x) or anniversary benefit (y)

## Retrieved Lessons
- Prioritize relocation-related sections for cross-city moves
- Follow explicit policy linkage between facts and sections
- Exclude sections when their conditions are false
- Maintain required order of section addition

## Execution Checklist
- Check cross_city_move status (true in this case)
- Verify support_requested flag (false in this case)
- Confirm normally_remote status (false in this case)
- Add section a (Appointment)
- Add section b (Onboarding contact)
- Do not add section e (Relocation support) due to false support_requested
- Do not add section f (Remote access) due to false normally_remote
- Do not add section c (Training schedule) due to false cohort_training
- Do not add section d (Equipment handover) due to false company_equipment
- Ensure sections x and y are excluded

## Cautions
- Policy may require sections based on combinations of facts
- Cannot assume requirements beyond specified facts
- Must follow exact policy linkage between facts and sections
- Maintain required order of section addition as per policy

Current observations and environment feedback always override this skill.