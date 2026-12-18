# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes using policy rules to determine conditional requirements.

## Possible Strategies
1. Always include "b" (Onboarding contact) as a mandatory section.
2. Add "c" (Training schedule) if `cohort_training` is true.
3. Exclude "d" (Equipment handover) when `company_equipment` is false.
4. Avoid adding "a", "f", "e", or "x" unless explicitly required by policy.

## Retrieved Lessons
- **Mandatory Sections**: "b" (Onboarding contact) is always required.
- **Training Schedule**: "c" is required when `cohort_training` is true.
- **Conditional Exclusions**: "d" is not required when `company_equipment` is false.
- **Policy Overrides**: Never assume requirements based on section names; follow explicit policy dependencies.

## Execution Checklist
- **Add "b"** (Onboarding contact) as a mandatory section.
- **Add "c"** (Training schedule) because `cohort_training` is true.
- **Exclude "d"** (Equipment handover) since `company_equipment` is false.
- **Do not add** "a", "f", "e", or "x" due to policy constraints.

## Cautions
- Avoid assuming requirements from section names; strictly follow policy dependencies.
- Ensure no sections are added that depend on unmet conditions (e.g., `cross_city_move` or `normally_remote`).
- Verify all decisions against the five facts in the work order.

Current observations and environment feedback always override this skill.