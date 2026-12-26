# Cross-City Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections for employees relocating from another city, using policy-defined rules and fact evaluations.

## Possible Strategies
1. Evaluate the five employee facts (cross_city_move, support_requested, company_equipment, normally_remote, cohort_training)
2. Apply policy rules to determine required sections based on fact combinations
3. Add sections incrementally using add_section() until all required sections are included

## Retrieved Lessons
- **multi-select-ol03-r04**: Cross-city move handling with rule engine requires explicit policy justification for each section
- **multi-select-ol03-r15**: Relocation support (section e) is only required when both cross_city_move and support_requested are true
- **multi-select-ol03-r03**: Equipment handover (section d) is conditional on company_equipment, and training schedule (section c) depends on cohort_training

## Execution Checklist
1. Confirm current facts: cross_city_move=true, support_requested=false, company_equipment=false, normally_remote=false, cohort_training=false
2. Evaluate each catalog entry against policy rules:
   - **a (Appointment)**: Required by policy for all onboarding cases (based on multi-select-ol03-r02)
   - **b (Onboarding contact)**: Always included for new hires (based on multi-select-ol03-r07)
   - **c (Training schedule)**: Only if cohort_training=true (not applicable here)
   - **d (Equipment handover)**: Only if company_equipment=true (not applicable here)
   - **e (Relocation support)**: Only if support_requested=true (not applicable here)
   - **f (Remote access)**: Only if normally_remote=true (not applicable here)
   - **x (Referral award)**: No evidence links to current facts
   - **y (Anniversary benefit)**: Not applicable to onboarding

3. Add required sections to draft:
   - **a (Appointment)**
   - **b (Onboarding contact)**

4. Submit the draft when all required sections are included

## Cautions
- Never assume sections based on names (e.g., "relocation" in section e)
- Only include sections explicitly required by policy rules
- Verify against all five employee facts before adding any section
- Avoid adding sections like x (Referral award) or y (Anniversary benefit) unless explicitly justified by policy

Current observations and environment feedback always override this skill.