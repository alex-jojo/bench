# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against the policy rules using the five facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Add sections that match required conditions based on explicit policy rules.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Structured evaluation process for section selection
- **multi-select-ol08-r01**: Cross-city move and support requested trigger relocation support (e)
- **multi-select-ol08-r13**: Support requested directly maps to relocation support section (e) when cross_city_move is true
- **multi-select-ol08-r02**: Appointment (a) and Onboarding contact (b) are standard mandatory sections
- **multi-select-ol08-r13**: Training schedule (c) is required when cohort_training is true

## Execution Checklist
1. **Add "a" (Appointment)** - Required for all new hires
2. **Add "b" (Onboarding contact)** - Standard mandatory section
3. **Add "c" (Training schedule)** - Required when cohort_training is true
4. **Add "e" (Relocation support)** - Required when both cross_city_move and support_requested are true
5. **Exclude "d" (Equipment handover)** - Not required when company_equipment is false
6. **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** - Not tied to any of the five facts

## Cautions
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules and employee facts
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.