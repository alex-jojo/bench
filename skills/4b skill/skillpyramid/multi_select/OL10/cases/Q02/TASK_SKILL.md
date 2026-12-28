# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct section IDs for an onboarding work order based on employee facts.

## Possible Strategies
1. Check each catalog entry independently based on the provided facts.
2. Apply sections that depend on the given facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
3. Ensure each required section is added exactly once.

## Retrieved Lessons
- Always include "Onboarding contact" (b) as it is a standard onboarding step.
- Include "Training schedule" (c) when cohort_training is true.
- Exclude "Equipment handover" (d) if company_equipment is false.
- Exclude "Relocation support" (e) if support_requested is false and cross_city_move is false.
- Exclude "Remote access" (f) if normally_remote is false.

## Execution Checklist
- Add "Onboarding contact" (b) as it is a required onboarding step.
- Add "Training schedule" (c) because cohort_training is true.
- Do not add "Equipment handover" (d) since company_equipment is false.
- Do not add "Relocation support" (e) as support_requested and cross_city_move are both false.
- Do not add "Remote access" (f) since normally_remote is false.

## Cautions
- Only add sections that directly depend on the provided facts.
- Ensure no duplicates or extra sections are added.
- Always verify the company's fixed policy for each section's applicability.