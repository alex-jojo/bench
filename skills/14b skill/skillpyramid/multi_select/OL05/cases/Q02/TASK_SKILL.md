# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding-work-order-processing: Select required sections from a catalog based on employee facts and company policy.

## Possible Strategies
Use the five defined facts to determine which catalog entries are required by checking each against the company's fixed policy, which may require sections based on one or two facts.

## Retrieved Lessons
- multi-select-ol05-r20: Appointment (a) is required when cohort training is scheduled (observed in step 1 with reward=1).
- multi-select-ol05-r01: Training schedule (c) is required when cohort_training is true (observed in step 3 with reward=1).
- multi-select-ol05-r03: Map facts to specific catalog entries (e.g., d when company_equipment=true, e when support_requested=true).
- multi-select-ol05-r04: Confirm c is required when cohort_training=true and exclude unrelated sections like x/y.
- multi-select-ol05-r07: Validate c is added when cohort_training=true and test conditional sections like f (remote access) based on normally_remote.

## Execution Checklist
1. Check if cohort_training=true → add Appointment (a) and Training schedule (c)
2. Check if company_equipment=true → add Equipment handover (d)
3. Check if support_requested=true → add Relocation support (e)
4. Check if normally_remote=true → add Remote access (f)
5. Exclude Referral award (x) and Anniversary benefit (y) unless explicitly requested
6. Avoid adding sections not explicitly required by the facts
7. Submit when draft contains required sections exactly once

## Cautions
- Do not assume sections are required based on name matches (e.g., "relocation support" ≠ support_requested=true)
- Avoid adding sections like x/y unless explicitly tied to the request
- Ensure no duplicates or missing required sections
- Verify conditional sections (e.g., f) against factual values (normally_remote)
- A single example cannot establish universal rules (e.g., d may be required unconditionally in some policies)

Current observations and environment feedback always override this skill.