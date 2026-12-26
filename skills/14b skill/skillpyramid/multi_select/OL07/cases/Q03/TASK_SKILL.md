# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on five defined employee attributes

## Possible Strategies
Evaluate each catalog section against the five defined facts using company policy rules to determine required sections

## Retrieved Lessons
- Equipment handover (d) is required when `company_equipment` is true (evidence: added in step 3, reward=1)
- Remote access (f) is required when `normally_remote` is true (evidence: added in step 5, reward=1)
- Relocation support (e) is excluded when `support_requested` is false (evidence: task failure after including it)
- Training schedule (c) is likely required when `cohort_training` is true (not tested in this case)
- Referral award (x) and Anniversary benefit (y) are unrelated to the provided facts (evidence: added in steps 6–7, but task failure implies they were unneeded)

## Execution Checklist
1. Parse work_order flags for the five defined facts
2. Check each catalog section against policy rules:
   - d (Equipment handover) is required when `company_equipment` is true
   - e (Relocation support) is excluded when `support_requested` is false
   - f (Remote access) is required when `normally_remote` is true
   - c (Training schedule) is not required when `cohort_training` is false
   - a (Appointment), b (Onboarding contact), x (Referral award), y (Anniversary benefit) have no direct fact dependencies in this case
3. Add required sections one at a time using `add_section(section)`
4. Submit final selection when draft contains exactly the required IDs

## Cautions
- Do not assume section requirements based on name matches alone
- Always verify against policy rules and available facts
- Avoid including sections with no direct fact dependencies unless policy explicitly requires them
- Task failure may indicate incorrect section inclusion (e.g., e, x, y in some trajectories)

Current observations and environment feedback always override this skill.