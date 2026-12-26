# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the exact set of required onboarding sections (a-y) based on employee attributes and company policy rules, avoiding assumptions based on section names.

## Possible Strategies
1. Parse employee facts: cross_city_move, support_requested, company_equipment, cohort_training, normally_remote
2. Map each catalog entry to policy rules:
   - a (Appointment) and b (Onboarding contact) are required for all onboarding workflows
   - e (Relocation support) is required if support_requested = true
   - d (Equipment handover) is required if company_equipment = true
   - c (Training schedule) is not required when cohort_training = false
   - f (Remote access) is not required when normally_remote = false
3. Add sections to the draft only when explicitly required by policy rules

## Retrieved Lessons
- Always include a (Appointment) and b (Onboarding contact) for all onboarding workflows (from multi-select-ol10-r19)
- e (Relocation support) is required when support_requested = true (from multi-select-ol10-r19 and R10)
- d (Equipment handover) is required when company_equipment = true (from multi-select-ol10-r19)
- Avoid adding x (Referral award) or y (Anniversary benefit) unless explicitly tied to referral/anniversary policies (from multi-select-ol10-r19)

## Execution Checklist
1. Add a (Appointment) to the draft
2. Add b (Onboarding contact) to the draft
3. If support_requested = true, add e (Relocation support)
4. If company_equipment = true, add d (Equipment handover)
5. Do not add c (Training schedule) when cohort_training = false
6. Do not add f (Remote access) when normally_remote = false
7. Do not add x or y without explicit policy justification

## Cautions
- Never assume a section is required based on its name (e.g., "Relocation support" does not automatically mean e is required)
- Always verify policy rules for each section before adding
- Avoid adding sections like x or y unless explicitly required by policy
- Ensure no sections are added without clear policy justification

Current observations and environment feedback always override this skill.