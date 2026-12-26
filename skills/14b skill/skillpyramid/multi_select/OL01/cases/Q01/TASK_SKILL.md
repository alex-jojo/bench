# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against employee facts using policy rules, adding only sections explicitly required by the evidence.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Always include section a (Appointment) for all new hires. Other sections depend on specific facts (cohort_training, company_equipment, support_requested, cross_city_move, normally_remote).
- **multi-select-ol01-r20**: Establishes fact-based selection methodology, emphasizing strict adherence to policy even when intuitive expectations conflict.
- **multi-select-ol01-r18**: Reinforces need to avoid assumptions based on section names; sections x and y are policy-driven inclusions, not attribute-dependent.

## Execution Checklist
1. **Parse employee facts** from work_order: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
2. **Evaluate each section** against policy rules:
   - **a (Appointment)**: Always include.
   - **c (Training schedule)**: Include if cohort_training is true.
   - **f (Remote access)**: Include if normally_remote is true.
   - **d (Equipment handover)**: Include if company_equipment is true.
   - **e (Relocation support)**: Include if both support_requested and cross_city_move are true.
   - **x (Referral award)** and **y (Anniversary benefit)**: Include based on company-wide policy (not directly tied to specific attributes).
3. **Add required section IDs** one at a time using `add_section(section)`.
4. **Submit** when the draft contains each required ID exactly once.

## Cautions
- Do not assume sections are required based on name similarity (e.g., "Relocation support" does not automatically imply cross_city_move).
- Only add sections explicitly required by policy and facts; avoid unneeded sections like x and y unless policy mandates them.
- Must follow exact submission format with one ID per turn.

Current observations and environment feedback always override this skill.