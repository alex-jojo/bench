# Onboarding Section Selection for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees who are normally remote, focusing on remote access and contact requirements.

## Possible Strategies
1. Always include section "b" (Onboarding contact) as a standard requirement
2. Add section "f" (Remote access) when normally_remote is true
3. Ensure mandatory appointment (section "a") via the appointment-required skill

## Retrieved Lessons
- From onboarding-section-selection-with-appointment: 
  - Section "a" (Appointment) is mandatory through the appointment-required skill
  - Section "f" (Remote access) is required when normally_remote is true
- From onboarding-section-selection-based-on-attributes: 
  - Section "b" (Onboarding contact) is always required

## Execution Checklist
1. Add section "b" (Onboarding contact) - Required for all remote employees
2. Add section "f" (Remote access) - Required when normally_remote is true (current profile)
3. Ensure section "a" (Appointment) is added via the appointment-required skill - Mandatory for all onboarding workflows

## Cautions
- Do not include sections "c" (Training schedule) or "d" (Equipment handover) as they depend on other attributes that are false
- Verify that the appointment-required skill is properly invoked for section "a"
- No need for relocation support (e) or anniversary benefit (y) as cross_city_move and support_requested are false

Current observations and environment feedback always override this skill.