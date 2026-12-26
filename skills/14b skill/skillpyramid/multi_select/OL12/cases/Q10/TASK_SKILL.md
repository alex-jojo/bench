# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee profile facts

## Possible Strategies
Evaluate each catalog entry against the five defined facts using explicit policy rules to determine inclusion. Prioritize sections directly tied to factual conditions over intuitive assumptions.

## Retrieved Lessons
- From multi-select-ol12-r17: Sections a (Appointment) is universally required for new hires. Sections x (Referral award) and y (Anniversary benefit) may be included when cross_city_move and support_requested are both true, though this connection is not explicitly codified in the policy.
- From multi-select-ol12-r09: Relocation support (e) is required when support_requested is true, regardless of cross_city_move. Training schedule (c) is required when cohort_training is true.
- From multi-select-ol12-r03: Equipment handover (d) is required when company_equipment is true. Remote access (f) may apply when normally_remote is true, but requires independent verification.

## Execution Checklist
1. Parse employee profile flags:
   - cohort_training = true
   - cross_city_move = true
   - support_requested = true
   - company_equipment = false
   - normally_remote = false

2. Apply policy rules:
   - **a (Appointment)**: Always required for new hires (universal rule)
   - **c (Training schedule)**: Required when cohort_training = true
   - **e (Relocation support)**: Required when support_requested = true
   - **d (Equipment handover)**: Excluded when company_equipment = false
   - **f (Remote access)**: Excluded when normally_remote = false
   - **x (Referral award)** and **y (Anniversary benefit)**: Unrelated to current facts, not required

3. Sequence section additions:
   - Add "a" first (universal requirement)
   - Add "c" for cohort training
   - Add "e" for relocation support request

## Cautions
- Avoid name-based assumptions (e.g., "Relocation support" does not automatically imply cross_city_move)
- Strictly follow policy rules even when they contradict intuitive mappings
- Do not include sections unless directly supported by the five defined facts
- Verify equipment and remote access conditions explicitly against company_equipment and normally_remote flags

Current observations and environment feedback always override this skill.