# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select task for onboarding work orders based on five boolean facts and company policy.

## Possible Strategies
Evaluate each catalog entry against the five boolean facts using the company's policy, adding sections that match required conditions. Focus on sections directly tied to confirmed facts.

## Retrieved Lessons
- multi-select-ol04-r15: Sections "a" (Appointment) and "b" (Onboarding contact) are typically required for onboarding tasks, while "e" (Relocation support) is triggered by cross-city moves or support requests.
- multi-select-ol04-r05: Section "e" is required when support_requested is true, even if cross_city_move is false.
- multi-select-ol04-r03: Sections "a" and "b" are often mandatory, while "e" may be excluded if cross_city_move is false.

## Execution Checklist
1. **Check support_requested**: If true, include section "e" (Relocation support) despite cross_city_move status.
2. **Include mandatory sections**: Always add "a" (Appointment) and "b" (Onboarding contact) for onboarding tasks.
3. **Exclude irrelevant sections**: Skip "d" (Equipment handover) when company_equipment is false, and avoid "x" (Referral award) and "y" (Anniversary benefit) as they are unrelated to the current facts.
4. **Verify conditions**: Confirm that no other facts (like cohort_training or normally_remote) require additional sections beyond "a", "b", and "e".

## Cautions
- Do not assume sections are required based on name matches alone; strictly follow policy rules and fact evaluations.
- Conflicting retrieved skills suggest "e" may be conditionally required based on support_requested, even if cross_city_move is false.
- Avoid adding sections like "c" (Training schedule) when cohort_training is false, as they were not rewarded in similar cases.

Current observations and environment feedback always override this skill.