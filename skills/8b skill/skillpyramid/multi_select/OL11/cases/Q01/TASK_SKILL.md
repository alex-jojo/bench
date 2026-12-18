# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required section IDs for onboarding workflows based on employee attributes and policy rules.

## Possible Strategies
1. Evaluate each section's requirements against the employee's attributes
2. Apply policy rules to determine necessary sections
3. Submit when all required sections are added

## Retrieved Lessons
- Relocation support (e) requires both support_requested and cross_city_move to be true. Since both are false, this section is not required.

## Execution Checklist
- Check if cohort_training is true (false) → no section c needed
- Check if company_equipment is true (false) → no section d needed
- Check if support_requested and cross_city_move are true (both false) → no section e needed
- Check if normally_remote is true (false) → no section f needed
- No other sections have policy dependencies met
- No active flags require additional sections

## Cautions
- Policy may require sections differently than their names suggest
- Avoid assumptions beyond explicit dependencies
- Submit when all required sections are added

Current observations and environment feedback always override this skill.