# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees based on cross-city move status and relocation support requests.

## Possible Strategies
Use cross_city_move and support_requested flags to determine required sections from the catalog. Follow specific policies for cross-city moves and relocation support.

## Retrieved Lessons
- **multi-select-ol01-r02**: When cross_city_move is true and support_requested is false, add **a (Appointment)**, **c (Training schedule)**, and **x (Referral award)**.
- **multi-select-ol01-r15**: Cross-city moves trigger **a (Appointment)**, **f (Remote Access)**, **x (Referral Award)**, and **y (Anniversary Benefit)**.
- **appointment-scheduling**: Always include **a (Appointment)** as a mandatory section.

## Execution Checklist
1. **Add a (Appointment)**: Mandatory for all onboarding workflows.
2. **Check cross_city_move**: True → Add **c (Training schedule)** (since cohort_training is false and cross_city_move is true).
3. **Check support_requested**: False → Skip **e (Relocation support)**.
4. **Add x (Referral award)**: Required for cross-city moves.
5. **Add f (Remote access)**: Triggered by cross_city_move being true.
6. **Add y (Anniversary benefit)**: Automatically included for cross-city onboarding.

## Cautions
- Do not assume section requirements based on names alone.
- Verify against policy dependencies.
- Cross-city moves may require additional validation.

Current observations and environment feedback always override this skill.