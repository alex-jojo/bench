# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and policy guidelines.

## Possible Strategies
Evaluate each section's applicability using the five facts and policy rules. Prioritize sections explicitly tied to employee status, excluding those dependent on unverified assumptions.

## Retrieved Lessons
- **Section a (Appointment)** is required for scheduling the welcome letter, aligning with the task of preparing a welcome letter for a new hire.
- **Section b (Onboarding contact)** is necessary for onboarding a new employee, as indicated by the task context.
- **Section c (Training schedule)** is included despite the employee not attending cohort training, suggesting a policy requiring training documentation regardless of cohort participation.
- **Section e (Relocation support)** is ruled out due to the employee not moving and not requesting support.
- **Section d (Equipment handover)** and **Section f (Remote access)** are excluded based on company_equipment and normally_remote facts.

## Execution Checklist
- **Check if cohort_training is true for section c**: False, so section c is not required.
- **Verify cross_city_move and support_requested for section e**: False, so section e is excluded.
- **Confirm company_equipment for section d**: False, so section d is excluded.
- **Assess normally_remote for section f**: False, so section f is excluded.
- **Select sections a (Appointment), b (Onboarding contact), and c (Training schedule)** based on policy and facts.

## Cautions
Avoid assuming section requirements based on names. Verify each section's dependency on explicit facts.