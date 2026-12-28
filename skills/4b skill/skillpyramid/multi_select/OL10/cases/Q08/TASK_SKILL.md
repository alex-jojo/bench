# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
1. Evaluate each section's applicability using the provided facts and policy rules.
2. Prioritize sections directly linked to the 'support_requested' fact.
3. Avoid assumptions based on section names alone.
4. Follow the policy's fixed application rules.

## Retrieved Lessons
- Use 'support_requested' as a primary filter.
- Avoid assumptions based on section names alone.
- Follow the policy's fixed application rules.

## Execution Checklist
- **Check 'support_requested'**: If true, include 'e (Relocation support)'.
- **Check 'cross_city_move'**: If true, consider 'e (Relocation support)' but only if 'support_requested' is true.
- **Check 'company_equipment'**: If true, include 'd (Equipment handover)'.
- **Check 'normally_remote'**: If true, include 'f (Remote access)'.
- **Check 'cohort_training'**: If true, include 'c (Training schedule)'.
- **Check 'anniversary benefit'**: If relevant to start date, include 'y (Anniversary benefit)'.

## Cautions
- Do not assume sections are required based on names.
- Verify each section's applicability independently.
- Ensure no extra or missing sections.
- Current observations and environment feedback always override this skill.