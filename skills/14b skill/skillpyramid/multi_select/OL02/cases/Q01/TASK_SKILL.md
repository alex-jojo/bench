# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Evaluate each section against the five defined facts using company policy
3. Avoid assumptions based on section names alone

## Retrieved Lessons
- **fact-driven-section-selection-policy**: Provides framework for evaluating sections against factual conditions
- **factual-condition-driven-section-selection-policy**: Reinforces need to base decisions strictly on explicit conditions
- **multi-select-ol02-r03**: Confirms "a" is always required and "f" is conditionally required based on normally_remote
- **multi-select-ol02-r06**: Highlights risks of adding sections not tied to facts (e.g., "d" when company_equipment is false)
- **multi-select-ol02-r08**: Confirms "d" is required when company_equipment is true
- **multi-select-ol02-r10**: Shows "a" and "b" may be required by default but other sections require explicit conditions

## Execution Checklist
1. Add "a" (Appointment) to draft
2. Check normally_remote: if true, add "f" (Remote access)
3. Check support_requested and cross_city_move: if both true, add "e" (Relocation support)
4. Check company_equipment: if true, add "d" (Equipment handover)
5. Check cohort_training: if true, add "c" (Training schedule)
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy
7. Submit when draft contains exactly the required IDs

## Cautions
- Do not assume sections are required based on name similarity to facts
- Must strictly follow company policy even when it contradicts intuitive expectations
- Must check each section independently against all applicable facts
- Avoid adding sections not explicitly triggered by the five facts

Current observations and environment feedback always override this skill.