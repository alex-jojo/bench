# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the five facts and apply according to company policy.

## Retrieved Lessons
- Always include a (Appointment) for onboarding
- Include c (Training schedule) when cohort training is true
- Include d (Equipment handover) when company equipment is true
- Exclude e (Relocation support) when cross-city move is false and support requested is false

## Execution Checklist
- Check if cohort training is true (section c)
- Check if company equipment is true (section d)
- Check if cross-city move is false (exclude section e)
- Check if support requested is false (exclude section e)
- Check if normally remote is false (exclude section f)

## Cautions
Do not assume section names indicate requirements; strictly follow policy and facts.