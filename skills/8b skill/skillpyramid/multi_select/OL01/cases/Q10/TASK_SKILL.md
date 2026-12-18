# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees based on their profile facts and company policy.

## Possible Strategies
1. Use cross_city_move and support_requested flags to determine required sections
2. Check cohort_training status for training schedule requirements
3. Include mandatory sections for cross-city moves
4. Exclude sections based on policy constraints

## Retrieved Lessons
- When cross_city_move is true and support_requested is true, include relocation support (e)
- Cross-city moves require appointment scheduling (a) and referral award (x)
- Training schedule (c) is required for cohort training
- Remote access (f) is included for cross-city moves
- Anniversary benefit (y) is automatically added for cross-city workflows

## Execution Checklist
- Add section a (Appointment) for cross-city moves
- Add section c (Training schedule) for cohort training
- Add section e (Relocation support) for requested support
- Add section f (Remote access) for cross-city moves
- Add section x (Referral award) for all cross-city workflows
- Add section y (Anniversary benefit) for cross-city workflows

## Cautions
- Do not assume section requirements based solely on names
- Verify policy constraints for each section
- Ensure no duplicate sections are added
- Submit only when all required sections are included

Current observations and environment feedback always override this skill.