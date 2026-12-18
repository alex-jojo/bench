# Onboarding Section Selection by Training Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes related to cohort training and other relevant factors.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section c (Training schedule) when cohort_training is true
3. Exclude section d (Equipment handover) when company_equipment is false
4. Never include sections x (Referral award) or y (Anniversary benefit) as they lack policy linkage to the provided facts

## Retrieved Lessons
- Always include a (Appointment) and b (Onboarding contact) regardless of other factors
- Include c (Training schedule) only when cohort_training is true
- Exclude d (Equipment handover) when company_equipment is false
- Never include x or y in any scenario

## Execution Checklist
- Check if cohort_training is true (current profile indicates true)
- Add section a (Appointment)
- Add section b (Onboarding contact)
- Add section c (Training schedule) because cohort_training is true
- Confirm company_equipment is false (no need to add d)
- Verify no other sections should be added based on current facts

## Cautions
- The policy may require sections differently than their names suggest
- Always verify against the fixed policy rules
- Maintain the required order of section addition as per policy
- Do not include sections without direct policy justification

Current observations and environment feedback always override this skill.