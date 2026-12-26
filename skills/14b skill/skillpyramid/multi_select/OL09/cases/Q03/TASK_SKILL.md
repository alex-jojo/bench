# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-step selection of onboarding sections based on employee profile flags and company policy

## Possible Strategies
1. Evaluate each catalog entry independently against the five defined flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply rules from retrieved skills that explicitly link section IDs to flag conditions
3. Avoid assumptions based on section names alone

## Retrieved Lessons
- Equipment handover (d) is required when company_equipment is true (evidence: initial request states equipment will be issued)
- Appointment (a) is required for onboarding tasks like welcome letters (evidence: task instruction explicitly mentions preparing a letter)
- Remote access (f) is required when normally_remote is true (not applicable here)
- Relocation support (e) is required when support_requested is true (not applicable here)
- Training schedule (c) is required when cohort_training is true (not applicable here)
- Referral award (x) and Anniversary benefit (y) are not supported by any facts in this case

## Execution Checklist
1. Check if company_equipment is true → Add "d" (Equipment handover)
2. Check if task involves preparing a letter → Add "a" (Appointment)
3. Verify all other flags (cohort_training, support_requested, normally_remote, cross_city_move) are false → Exclude other sections
4. Submit when draft contains exactly ["a", "d"]

## Cautions
- Do not assume section requirements based on name matches alone
- Strictly follow policy rules and fact evaluations
- Avoid adding sections like x/y unless explicitly required by policy
- Task failure may occur if sections are missing, duplicated, or irrelevant

Current observations and environment feedback always override this skill.