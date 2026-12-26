# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections (a-f,x,y) for new employees based on five factual attributes and company policy rules.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy rules, adding only sections explicitly required by the evidence.

## Retrieved Lessons
- **onboarding-section-selection-policy**: Provides core selection logic, including always including section a (Appointment) and conditionally including c (Training schedule) when cohort_training is true.
- **multi-select-ol01-r20**: Confirms that sections a, c, and f are conditionally included based on specific attributes, while x and y may be policy-driven inclusions.
- **multi-select-ol01-r18**: Emphasizes fact-based inclusion for sections d, e, and f, and clarifies that a is required for all onboarding tasks.

## Execution Checklist
1. **Always include** section a (Appointment) for all new hires.
2. **Include** section c (Training schedule) if cohort_training is true.
3. **Exclude** section f (Remote access) if normally_remote is false.
4. **Exclude** sections d (Equipment handover) and e (Relocation support) if their corresponding facts are false.
5. **Exclude** sections x (Referral award) and y (Anniversary benefit) unless explicitly mandated by company policy (not tied to specific attributes in this case).

## Cautions
- Do not assume sections are required based on name matching; must strictly follow policy rules.
- Avoid adding sections not explicitly mandated by the facts.
- Verify each catalog entry independently against the five facts.

Current observations and environment feedback always override this skill.