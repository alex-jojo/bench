# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee facts and company policy.

## Possible Strategies
Evaluate each catalog section against the five facts using company policy rules, selecting only those explicitly triggered by the facts.

## Retrieved Lessons
- From multi-select-ol09-r15: Focus on "support requested" fact matching "Relocation support" section (e) when true.
- From multi-select-ol09-r12: Use fact-based evaluation for section selection, confirming that:
  - Equipment handover (d) requires company_equipment = true
  - Remote access (f) requires normally_remote = true
  - Relocation support (e) requires support_requested = true

## Execution Checklist
1. Parse work order flags:
   - cohort_training = false
   - company_equipment = false
   - cross_city_move = false
   - support_requested = true
   - normally_remote = false

2. Apply policy rules:
   - Add "a" (Appointment) for onboarding tasks like welcome letters
   - Add "e" (Relocation support) when support_requested = true
   - Exclude "c" (Training schedule) since cohort_training = false
   - Exclude "d" (Equipment handover) since company_equipment = false
   - Exclude "f" (Remote access) since normally_remote = false
   - Exclude "x" (Referral award) and "y" (Anniversary benefit) as they're unrelated to current facts

3. Add sections one at a time using add_section()

## Cautions
Do not assume section requirements based on name similarity; strictly follow policy rules. Verify each section against facts independently. Avoid adding sections not explicitly triggered by the work order flags.

Current observations and environment feedback always override this skill.