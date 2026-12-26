# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Evaluate each of the five factual conditions (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Check each catalog entry against the policy rules:
   - Training schedule (c) is required if cohort_training is true
   - Equipment handover (d) is required if company_equipment is true
   - Relocation support (e) is required if support_requested is true
   - Remote access (f) is required if normally_remote is true
   - Appointment (a) is likely always required for onboarding
3. Include sections that match the policy requirements for the observed facts
4. Exclude sections that contradict the facts or lack policy justification

## Retrieved Lessons
- From onboarding-section-selection-policy: Always verify sections against explicit facts and policy rules
- From multi-select-ol08-r15: Training schedule (c) and equipment handover (d) are required when their respective facts are true
- From multi-select-ol08-r16: Appointment (a) is always required for onboarding

## Execution Checklist
1. Check if cohort_training is true → add Training schedule (c)
2. Check if company_equipment is true → add Equipment handover (d)
3. Check if support_requested is true → add Relocation support (e)
4. Check if normally_remote is true → add Remote access (f)
5. Add Appointment (a) as a standard onboarding requirement
6. Exclude sections not directly tied to the five factual conditions
7. Verify selections against the catalog and policy to ensure completeness

## Cautions
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules for each section
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.