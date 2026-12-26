# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee facts and company policy, ensuring compliance with mandatory requirements.

## Possible Strategies
Use employee facts to evaluate catalog entries against company policy, selecting sections that meet conditional requirements. Always include the Appointment section, and conditionally add others based on specific facts.

## Retrieved Lessons
- **multi-select-ol06-r03**: Always include "a" (Appointment) and "f" (Remote access) when normally_remote is true. Include "x" (Referral award) and "y" (Anniversary benefit) as mandatory benefits.
- **multi-select-ol06-r08**: Include "e" (Relocation support) only when support_requested is true. Avoid "d" (Equipment handover) when company_equipment is false.

## Execution Checklist
1. **Always add "a" (Appointment)** via the universal appointment requirement.
2. **Add "f" (Remote access)** if `normally_remote` is true.
3. **Exclude "d" (Equipment handover)** if `company_equipment` is false.
4. **Exclude "e" (Relocation support)** if `support_requested` is false.
5. **Exclude "c" (Training schedule)** if `cohort_training` is false.
6. **Exclude "x" (Referral award) and "y" (Anniversary benefit)** unless explicitly required by policy or facts.

## Cautions
- Do not assume a section is required based solely on its name matching a fact.
- Avoid adding sections that depend on unconfirmed facts or unstated policy rules.
- Always verify the universal appointment requirement is applied first.

Current observations and environment feedback always override this skill.