# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee profile flags and company policy rules

## Possible Strategies
Evaluate each catalog entry against the five defined facts using company policy rules that may differ from intuitive expectations. Check for explicit fact dependencies and avoid assumptions based on section names.

## Retrieved Lessons
- From multi-select-ol09-r15: Equipment handover (d) is required when company_equipment is true, and remote access (f) is required when normally_remote is true.
- From multi-select-ol09-r18: Appointment (a) was included in a successful submission, but its requirement depends on policy, not just the name.

## Execution Checklist
1. Parse employee profile flags: company_equipment = true, cross_city_move = true, normally_remote = true, cohort_training = false, support_requested = false
2. Evaluate each catalog entry:
   - **d (Equipment handover)**: Required because company_equipment is true
   - **f (Remote access)**: Required because normally_remote is true
   - **a (Appointment)**: Possibly required based on onboarding letter context, but policy does not explicitly link it to the current facts
   - **e (Relocation support)**: Not required because support_requested is false
   - **x (Referral award) and y (Anniversary benefit)**: Not required as no facts explicitly link to them
3. Add sections d and f to the draft
4. Submit the draft containing only d and f

## Cautions
- Do not assume section requirements based solely on name matches; always verify against policy rules and fact combinations
- Avoid adding sections like x and y unless explicitly required by policy
- Ensure no duplicates and complete submission when draft contains exactly the required section IDs

Current observations and environment feedback always override this skill.