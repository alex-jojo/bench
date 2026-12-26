# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on explicit factual conditions from the work order, applying company-specific rules that may differ from intuitive expectations

## Possible Strategies
Evaluate each catalog entry against explicit factual conditions from the work order, applying company-specific rules that may differ from intuitive expectations

## Retrieved Lessons
- **fact-driven-section-selection-policy**: Provides foundational logic for mapping facts to sections. Always include "a" (Appointment). Include "f" (Remote access) if normally_remote = true. Include "e" (Relocation support) if support_requested = true AND cross_city_move = true. Include "d" (Equipment handover) if company_equipment = true. Include "c" (Training schedule) if cohort_training = true. Exclude "x" and "y" unless explicitly required.
- **factual-condition-driven-section-selection-policy**: Emphasizes explicit condition checks over intuitive assumptions. Verifies against policy to avoid assumptions based on section names.
- **multi-select-ol02-r13**: Demonstrates employee attribute-based selection methodology. Confirms "a" is always required. Shows that "d" and "f" can be conditionally required based on equipment and remote status.

## Execution Checklist
1. Always include "a" (Appointment) for all onboarding
2. Include "f" (Remote access) if normally_remote = true
3. Include "d" (Equipment handover) if company_equipment = true
4. Exclude "e" (Relocation support) if support_requested = false or cross_city_move = false
5. Exclude "c" (Training schedule) if cohort_training = false
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy
7. Verify against policy to avoid assumptions based on section names

## Cautions
- Do not assume section requirements based solely on name matches
- Verify each selection against explicit policy rules
- Consider interactions between multiple facts for complex cases

Current observations and environment feedback always override this skill.