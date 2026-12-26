# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Evaluate each of the five factual conditions (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Cross-reference each catalog entry against policy rules
3. Include sections that match the policy requirements for the observed facts
4. Exclude sections that contradict the facts or lack policy justification

## Retrieved Lessons
- Always verify sections against explicit facts rather than assuming requirements based on section names (multi-select-ol08-r15)
- Equipment handover (d) is required when company_equipment is true (multi-select-ol08-r18)
- Appointment (a) is likely a universal requirement for onboarding (multi-select-ol08-r15)
- Exclude sections not directly tied to the five factual conditions (multi-select-ol08-r18)

## Execution Checklist
1. Confirm company_equipment status from work_order.flags
2. If company_equipment is true, add section d (Equipment handover)
3. Add section a (Appointment) as standard onboarding requirement
4. Verify no other sections are required based on the five facts
5. Submit the draft containing exactly [a, d]

## Cautions
- Never assume section requirements based on section names alone
- Always follow policy rules even if they contradict intuitive expectations
- Verify each catalog entry independently against the facts
- Exclude sections like x (Referral award) and y (Anniversary benefit) which are unrelated to the five facts

Current observations and environment feedback always override this skill.