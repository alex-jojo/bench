# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against explicit policy rules using the five factual conditions: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Do not assume requirements based on section names alone.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Structured policy evaluation process requiring explicit fact-policy mappings.
- **multi-select-ol08-r02**: Fact-based selection patterns showing "Appointment (a)" and "Equipment handover (d)" are required when company_equipment is true.
- **multi-select-ol08-r04**: Work order processing logic emphasizing strict policy adherence even when facts contradict intuitive expectations.

## Execution Checklist
1. **Evaluate "Appointment (a)"**: Always include as standard for new hires (observed in multiple trajectories).
2. **Evaluate "Onboarding contact (b)"**: Include as standard for new hires (observed in multiple trajectories).
3. **Evaluate "Equipment handover (d)"**: Include when company_equipment is true (explicit policy rule).
4. **Evaluate "Relocation support (e)"**: Exclude since support_requested is false (even though cross_city_move is true, policy requires both conditions).
5. **Exclude other sections**: "Training schedule (c)", "Remote access (f)", "Referral award (x)", and "Anniversary benefit (y)" have no explicit policy justification for this case.

## Cautions
- Never assume section requirements based on section names alone (e.g., "Relocation support (e)" requires both cross_city_move and support_requested).
- Strictly follow policy rules even when they contradict intuitive expectations (e.g., "Equipment handover (d)" is required when company_equipment is true).
- Maintain strict separation between fact evaluation and section inclusion logic.

Current observations and environment feedback always override this skill.