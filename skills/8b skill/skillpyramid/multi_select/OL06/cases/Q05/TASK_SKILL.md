# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section c (Training schedule) when cohort_training is true
3. Add section f (Remote access) when normally_remote is true
4. Always include section x (Referral award) as a mandatory benefit
5. Avoid adding sections d (Equipment handover), e (Relocation support), or y (Anniversary benefit) unless explicitly required by policy conditions

## Retrieved Lessons
- **Always include a and b**: These are fundamental for all onboarding workflows
- **Conditionally add c**: Directly tied to cohort_training status
- **Mandate f for remote workers**: Explicitly required when normally_remote is true
- **Always include x**: Referral award is a fixed requirement regardless of other factors
- **Exclude d, e, y**: No policy conditions justify these sections with the current facts

## Execution Checklist
1. Add section a (Appointment) - Required for all onboarding
2. Add section b (Onboarding contact) - Mandatory initial communication
3. Add section c (Training schedule) - Cohort training is true
4. Add section f (Remote access) - Employee works remotely
5. Add section x (Referral award) - Fixed requirement

## Cautions
- Do not include sections d, e, or y without explicit policy justification
- Verify all sections match the specified conditions in the employee's attributes
- Follow the exact conditions from the merged policy rules
- Avoid assumptions about unlisted conditions

Current observations and environment feedback always override this skill.