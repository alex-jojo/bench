# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by mapping employee attributes to policy rules through explicit factual conditions

## Possible Strategies
1. Always include "a" (Appointment) for all onboarding
2. Include "c" (Training schedule) if cohort_training = true
3. Include "d" (Equipment handover) if company_equipment = true
4. Exclude "e" (Relocation support) when cross_city_move = false
5. Exclude "f" (Remote access) when normally_remote = false
6. Exclude "x" and "y" unless explicitly required by policy

## Retrieved Lessons
- fact-driven-section-selection-policy: Establishes factual mapping to sections
- multi-select-ol02-r03: Indicates cohort/company facts trigger specific sections
- multi-select-ol02-r06: Confirms equipment and training facts are directly linked to sections
- multi-select-ol02-r10: Reinforces fact-based selection over name-based assumptions

## Execution Checklist
1. Add "a" (Appointment) - Always required
2. Add "c" (Training schedule) - When cohort_training = true
3. Add "d" (Equipment handover) - When company_equipment = true
4. Verify cross_city_move = false → exclude "e"
5. Verify normally_remote = false → exclude "f"
6. Ensure no other sections are added
7. Submit when draft contains exactly ["a", "c", "d"]

## Cautions
- Section names do not guarantee inclusion
- Policy rules must be explicitly verified
- Avoid adding sections based on assumptions about their names
- Always check cross_city_move and normally_remote conditions explicitly

Current observations and environment feedback always override this skill.