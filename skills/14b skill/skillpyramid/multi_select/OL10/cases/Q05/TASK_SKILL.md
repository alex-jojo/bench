# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections (a-y) based on employee attributes and policy rules through conditional logic

## Possible Strategies
1. Evaluate each catalog entry against policy conditions using employee attributes
2. Add sections only when explicitly required by policy, not based on section names
3. Verify each selection independently against facts

## Retrieved Lessons
- Training Schedule (c) is required when cohort_training is true (from multi-select-ol10-r04)
- Remote Access (f) is required when normally_remote is true (from multi-select-ol10-r04)
- Sections must be selected based on policy rules, not assumptions about section names (from onboarding-section-selection-policy)
- Avoid adding sections without explicit policy justification (from onboarding-section-selection-logic)

## Execution Checklist
1. Check if cohort_training is true → add section c (Training Schedule)
2. Check if normally_remote is true → add section f (Remote Access)
3. Verify company_equipment is false → exclude section d (Equipment Handover)
4. Confirm support_requested and cross_city_move are false → exclude section e (Relocation Support)
5. Ensure no sections are added without explicit policy justification
6. Submit when draft contains exactly c and f

## Cautions
- Do not assume sections are required based on their names (e.g., "Appointment" for start dates)
- Verify each section against policy conditions independently
- Exclude sections like d, e, x, y when no supporting facts exist
- Follow exact policy mappings between facts and sections

Current observations and environment feedback always override this skill.