# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select of onboarding sections based on employee facts while enforcing universal appointment requirement

## Possible Strategies
Evaluate each catalog entry against the five facts using policy rules, prioritizing universal requirements and fact-dependent triggers. Avoid name-based assumptions.

## Retrieved Lessons
- **Universal Appointment Requirement**: Section "a" (Appointment) must always be included first via [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
- **Cohort Training → Training Schedule**: Section "c" is required when `cohort_training = true` (confirmed in R01)
- **Fact Dependency Validation**: Cross-check each section against policy constraints (e.g., "e" only when `support_requested = true`)

## Execution Checklist
1. Include section "a" (Appointment) via universal-appointment-requirement
2. Add section "c" (Training schedule) when `cohort_training = true`
3. Exclude sections "d", "e", "f", "x", "y" as their triggering facts are false in current profile
4. Verify no sections are added unless explicitly required by policy rules

## Cautions
- Avoid assuming sections are required based on name similarity (e.g., "relocation support" ≠ `support_requested`)
- Handle false flags correctly (e.g., `company_equipment = false` excludes "d")
- Ensure universal appointment requirement is always applied first

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: universal-appointment-requirement | when: the workflow needs universal-appointment-requirement | provides: Appointment (a) is universally required for all onboarding tasks regardless of other conditions]