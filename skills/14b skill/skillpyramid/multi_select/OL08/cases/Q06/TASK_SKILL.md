# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Evaluate each of the five factual conditions (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Check each catalog entry against the policy rules using fact-based dependencies
3. Include sections that match the policy requirements for the observed facts
4. Exclude sections that contradict the facts or lack policy justification
5. Verify selections against the catalog and policy to ensure completeness

## Retrieved Lessons
- From onboarding-section-selection-policy: Strictly evaluate sections against explicit fact-policy mappings
- From multi-select-ol08-r18: Appointment (a) is required for all onboarding tasks
- From multi-select-ol08-r15: Remote Access (f) is required when normally_remote is true
- From multi-select-ol08-r16: Avoid assumptions about universal requirements (e.g., a may not always apply)
- From multi-select-ol08-r04: Verify dependencies for a, d, and f through multiple examples

## Execution Checklist
1. Confirm normally_remote status (true in this case)
2. Add Appointment (a) as it is universally required for onboarding
3. Add Remote Access (f) as normally_remote is true
4. Exclude sections not directly tied to the five facts (e.g., d, e, x, y)
5. Verify no sections are included without explicit policy justification

## Cautions
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules for each section
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.