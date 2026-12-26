# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required onboarding sections (a-y) for a new employee based on their attributes and company policy rules.

## Possible Strategies
1. Evaluate each of the five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against policy rules
2. Apply conditional logic to determine which sections are required based on attribute combinations
3. Add sections to the draft only when explicitly required by policy rules (not assumptions based on section names)

## Retrieved Lessons
- From onboarding-section-selection-policy: Sections must be selected based on policy rules, not section names or common expectations. Each section can depend on one or two specific facts.
- From multi-select-ol10-r11: Relocation support (e) is required when support_requested is true, even if cross_city_move is false. Appointment (a) and Onboarding contact (b) are always required for onboarding workflows.

## Execution Checklist
1. Check if support_requested is true → Add section e (Relocation support)
2. Always add sections a (Appointment) and b (Onboarding contact) for all onboarding workflows
3. Check if cohort_training is true → Add section c (Training schedule) if applicable
4. Check if normally_remote is true → Add section f (Remote access) if applicable
5. Check if company_equipment is true → Add section d (Equipment handover) if applicable
6. Do not add sections x (Referral award) or y (Anniversary benefit) unless explicitly required by policy
7. Submit the final draft when all required sections are added

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "Relocation support" does not automatically imply cross-city move)
- Must strictly follow company policy rules even if they contradict intuitive expectations
- Each section must be evaluated independently against the facts
- Avoid adding sections x or y unless explicitly justified by the request

Current observations and environment feedback always override this skill.