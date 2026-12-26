# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee profile facts

## Possible Strategies
Evaluate each catalog entry against the five facts using company policy rules, checking for mandatory, conditional, or excluded sections

## Retrieved Lessons
- From multi-select-ol07-r01: Remote access (f) is required when normally_remote is true
- From multi-select-ol07-r13: Relocation support (e) is included when support_requested is true
- From multi-select-ol07-r15: Training schedule (c) is required when cohort_training is true

## Execution Checklist
1. Check if cohort_training is true → add "c" (Training schedule)
2. Check if normally_remote is true → add "f" (Remote access)
3. Check if company_equipment is true → add "d" (Equipment handover) if applicable
4. Check if support_requested is true → add "e" (Relocation support) if applicable
5. Exclude "a" (Appointment), "b" (Onboarding contact), "x" (Referral award), and "y" (Anniversary benefit) as they are not conditionally required by current facts

## Cautions
- Do not assume section requirements based solely on name matches
- Follow company policy rules even if they contradict expectations
- Verify each section against the five facts independently

Current observations and environment feedback always override this skill.