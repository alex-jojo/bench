# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
1. Evaluate each of the five factual conditions (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Check each catalog entry against explicit policy rules
3. Include sections that match the policy requirements for the observed facts
4. Exclude sections that contradict the facts or lack policy justification

## Retrieved Lessons
- **onboarding-section-selection-policy**: Structured evaluation process for section selection
- **multi-select-ol08-r01**: Cross-city move correlation with onboarding sections
- **multi-select-ol08-r12**: Current context evaluation for section applicability

## Execution Checklist
1. Parse work_order flags:
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: true
   - support_requested: false
   - normally_remote: false

2. Evaluate each catalog entry:
   - **a (Appointment)**: Required for all new hires (standard inclusion)
   - **b (Onboarding contact)**: Required for all new hires (standard inclusion)
   - **c (Training schedule)**: Not required (cohort_training is false)
   - **d (Equipment handover)**: Not required (company_equipment is false)
   - **e (Relocation support)**: Not required (support_requested is false)
   - **f (Remote access)**: Not required (normally_remote is false)
   - **x (Referral award)**: Not required (no direct policy link)
   - **y (Anniversary benefit)**: Not required (no direct policy link)

3. Add required sections:
   - Add "a" (Appointment)
   - Add "b" (Onboarding contact)

4. Submit when all required sections are selected

## Cautions
- Never assume section requirements based solely on section names
- Always verify against explicit policy rules and facts
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.