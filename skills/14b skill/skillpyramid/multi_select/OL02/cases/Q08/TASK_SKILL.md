# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select of onboarding sections based on employee attributes and company policy

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, adding sections that match factual conditions without assuming name-based relevance

## Retrieved Lessons
- High-level policies confirm "a" (Appointment) is always required
- "e" (Relocation support) requires both support_requested and cross_city_move to be true
- "f" (Remote access) is conditionally required when normally_remote is true
- "d" (Equipment handover) depends on company_equipment being true
- "c" (Training schedule) is required when cohort_training is true
- "x" and "y" are excluded unless explicitly required by policy

## Execution Checklist
1. Always add "a" (Appointment) first
2. Check if normally_remote is true → add "f" (Remote access)
3. Check if support_requested and cross_city_move are both true → add "e" (Relocation support)
4. Check if company_equipment is true → add "d" (Equipment handover)
5. Check if cohort_training is true → add "c" (Training schedule)
6. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required
7. Verify against policy to avoid assumptions based on section names

## Cautions
- Do not assume section relevance based solely on name matching
- Policy rules may differ from intuitive expectations
- Only add sections that explicitly match factual conditions
- Verify all selections against the five facts and policy rules

Current observations and environment feedback always override this skill.