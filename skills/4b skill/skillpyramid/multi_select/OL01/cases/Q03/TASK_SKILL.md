# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on employee attributes and company policy.

## Possible Strategies
Use the five employee facts to determine which sections apply, delegating to onboarding-requirements for fact-driven decisions.

## Retrieved Lessons
- onboarding-requirements (fact-based section selection)
- multi-select-ol01-r03 (delegation to onboarding-requirements)

## Execution Checklist
1. Check if company_equipment is true → add section d (Equipment handover).
2. Check if cohort_training is true → add section c (Training schedule).
3. Check if normally_remote is true → add section f (Remote access).
4. Check if cross_city_move is true and support_requested is true → add section e (Relocation support).
5. Check if specific start date is provided → add section a (Appointment).

## Cautions
- Policy may differ from literal interpretations of section names; always verify against the catalog and facts.
- Only add sections explicitly required by the policy and employee facts.
- Ensure no untested or unsupported sections are included.