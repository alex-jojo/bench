# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to relocation and remote work conditions.

## Possible Strategies
1. Always add foundational sections a (Appointment) and b (Onboarding contact)
2. Add relocation support section e when cross_city_move is true and support_requested is true
3. Exclude conditional sections c (Training schedule) and d (Equipment handover) when their requirements (cohort_training and company_equipment) are false
4. Never include sections x (Referral award) or y (Anniversary benefit)

## Retrieved Lessons
- Prioritize relocation-related sections when cross_city_move is true
- Always include a (Appointment) and b (Onboarding contact) as foundational requirements
- Verify policy dependencies for each section before inclusion
- Exclude sections when their conditional requirements are not met

## Execution Checklist
- Check if cross_city_move is true → Add section a
- Check if support_requested is true → Add section b
- Check if normally_remote is true → Add section f (if applicable)
- Verify cohort_training is false → Exclude section c
- Verify company_equipment is false → Exclude section d
- Ensure sections x and y are never added

## Cautions
- Do not add sections without direct policy justification
- Verify all conditions before section inclusion
- Maintain exact order of section addition as per policy
- Avoid duplicate selections

Current observations and environment feedback always override this skill.