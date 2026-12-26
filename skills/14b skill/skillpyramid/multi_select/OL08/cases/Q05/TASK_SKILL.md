# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Evaluate each catalog entry against explicit policy rules
2. Prioritize sections tied to observed facts (cohort_training, normally_remote)
3. Verify mandatory sections like Appointment (a) based on historical trajectories
4. Exclude sections with no factual basis (e.g., Anniversary Benefit y)

## Retrieved Lessons
- Always verify sections against explicit facts rather than assuming requirements based on section names (onboarding-section-selection-policy)
- Training Schedule (c) is required when cohort_training is true (multi-select-ol08-r15)
- Remote Access (f) is required when normally_remote is true (multi-select-ol08-r15)
- Appointment (a) is likely a mandatory section for all onboarding (multi-select-ol08-r16)

## Execution Checklist
1. Confirm cohort_training status: 
   - If true, add Training Schedule (c)
2. Confirm normally_remote status: 
   - If true, add Remote Access (f)
3. Always add Appointment (a) as it appears mandatory
4. Exclude sections requiring unobserved facts (e.g., support_requested, company_equipment)
5. Verify no sections are added without explicit policy justification

## Cautions
- Do not assume universal requirements for sections like Appointment (a) without explicit policy confirmation
- Exclude sections like Relocation Support (e) when support_requested is false
- Avoid adding sections with no factual basis (e.g., Anniversary Benefit y)
- Verify Equipment Handover (d) only if company_equipment is true

Current observations and environment feedback always override this skill.