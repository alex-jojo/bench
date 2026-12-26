# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
1. Always include section a (Appointment) for all new hires
2. Evaluate conditional inclusions based on:
   - Training schedule (c) if cohort_training is true
   - Remote access (f) if normally_remote is true
   - Equipment handover (d) if company_equipment is true
   - Relocation support (e) only if both support_requested and cross_city_move are true
3. Treat x (Referral award) and y (Anniversary benefit) as policy-driven inclusions not tied to specific attributes

## Retrieved Lessons
- From onboarding-section-selection-policy: Always include section a for new hires, follow policy rules strictly even if they contradict intuitive expectations
- From multi-select-ol01-r01: Confirm remote access (f) is conditionally required based on normally_remote status
- From multi-select-ol01-r13: Verify equipment handover (d) depends explicitly on company_equipment status

## Execution Checklist
1. Add section a (Appointment) first - always required
2. Check if cohort_training is true → add section c (Training schedule)
3. Check if normally_remote is true → add section f (Remote access)
4. Check if company_equipment is true → add section d (Equipment handover)
5. Check if both support_requested and cross_city_move are true → add section e (Relocation support)
6. Do not add sections x or y unless explicitly required by company policy (not tied to specific attributes in this case)
7. Submit when all required sections are added exactly once

## Cautions
- Do not assume section requirements based solely on section names
- Policy rules may have non-intuitive conditions (e.g., relocation support requires both support request and cross-city move)
- Must strictly follow company's fixed policy, not general expectations
- Sections x and y should only be included if explicitly required by company policy, not based on attribute matching

Current observations and environment feedback always override this skill.