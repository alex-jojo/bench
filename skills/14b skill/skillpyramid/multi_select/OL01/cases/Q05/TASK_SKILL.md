# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against employee facts using policy rules, checking for dependencies on cohort_training, normally_remote, and other flags. Always include a (Appointment). Include c (Training schedule) if cohort_training is true. Include f (Remote access) if normally_remote is true. Exclude d (Equipment handover) when company_equipment is false. Exclude e (Relocation support) when support_requested or cross_city_move are false. Treat x and y as policy-driven inclusions unless explicitly justified by facts.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Policy-based section selection using employee attributes
- **multi-select-ol01-r18**: Section selection based on onboarding facts (e.g., include d when company_equipment is true, e when support_requested and cross_city_move are true)
- **multi-select-ol01-r20**: Section selection based on employee onboarding facts (e.g., always include a, b, c, f when applicable)

## Execution Checklist
1. **Add section a** (Appointment) - Always required for new hires
2. **Add section c** (Training schedule) - Required if cohort_training is true
3. **Add section f** (Remote access) - Required if normally_remote is true
4. **Exclude sections d** (Equipment handover) and **e** (Relocation support) - Not applicable here (company_equipment = false, support_requested = false)
5. **Exclude sections x** (Referral award) and **y** (Anniversary benefit) - No facts justify inclusion
6. **Submit** when all required sections (a, c, f) are added exactly once

## Cautions
Do not assume section requirements based on name matching alone. Strictly follow policy rules and fact dependencies. Verify that x and y are only included when explicitly justified by company policy, not employee attributes. 

Current observations and environment feedback always override this skill.