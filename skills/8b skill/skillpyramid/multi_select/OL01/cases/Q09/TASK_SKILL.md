# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees based on cross-city move and relocation support flags.

## Possible Strategies
1. Use cross_city_move and support_requested flags to determine required sections
2. Follow catalog rules for section inclusion/exclusion
3. Prioritize mandatory sections from policy guidelines

## Retrieved Lessons
- When cross_city_move is true and support_requested is true, include:
  - a (Appointment) - Mandatory for all onboarding workflows
  - e (Relocation support) - Required when support is requested
  - f (Remote access) - Required for cross-city moves
  - x (Referral award) - Standard benefit for all onboarding
  - y (Anniversary benefit) - Standard benefit for all onboarding
- When cross_city_move is true and normally_remote is false, include:
  - c (Training schedule) - Required for cross-city moves regardless of cohort training status

## Execution Checklist
1. Add section a (Appointment) - Mandatory for all onboarding workflows
2. Add section e (Relocation support) - Required when support is requested
3. Add section f (Remote access) - Required for cross-city moves
4. Add section x (Referral award) - Standard benefit for all onboarding
5. Add section y (Anniversary benefit) - Standard benefit for all onboarding
6. Add section c (Training schedule) - Required for cross-city moves

## Cautions
- Ensure all sections are added exactly once
- Do not include sections not explicitly required by policy
- Verify all flags match the current work order conditions

Current observations and environment feedback always override this skill.