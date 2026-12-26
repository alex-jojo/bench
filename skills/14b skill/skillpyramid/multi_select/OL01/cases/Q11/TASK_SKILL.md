# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against the five facts using explicit policy rules, checking for direct dependencies on company_equipment, cross_city_move, support_requested, normally_remote, and cohort_training.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides framework for evaluating sections against employee attributes
- **multi-select-ol01-r01**: Suggests consideration of cross-city move and remote work factors
- **multi-select-ol01-r13**: Indicates potential dependencies between equipment and relocation factors

## Execution Checklist
1. **Always include** section `a` (Appointment) for all new hires
2. **Include** section `d` (Equipment handover) if `company_equipment` is true
3. **Include** section `f` (Remote access) if `normally_remote` is true
4. **Exclude** section `e` (Relocation support) since `support_requested` is false
5. **Exclude** section `c` (Training schedule) since `cohort_training` is false
6. **Exclude** sections `x` and `y` (Referral award/Anniversary benefit) as they are not tied to the provided facts

## Cautions
- Do not assume sections are required based solely on matching names to facts
- Must strictly follow policy rules even if they contradict intuitive expectations
- Must check each catalog entry independently

Current observations and environment feedback always override this skill.