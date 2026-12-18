# Onboarding Section Selector for Cross-City Relocation with Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees with cross-city moves and relocation support requests based on policy rules and employee attributes

## Possible Strategies
1. Verify cross_city_move and support_requested conditions
2. Apply policy rules for cross-city relocation with support requests
3. Ensure compliance with mandatory appointment requirements

## Retrieved Lessons
- **multi-select-ol03-r04**: When cross_city_move = true and support_requested = true, add sections 'a' (Appointment), 'x' (Referral award), and 'y' (Anniversary benefit)
- **onboarding-section-selector**: Add section 'e' (Relocation support) when support_requested = true
- **multi-select-ol03-r19**: Always include 'a' (Appointment) as a mandatory section

## Execution Checklist
1. Add section 'a' (Appointment) - Mandatory for all onboarding processes
2. Add section 'e' (Relocation support) - Required when support_requested = true
3. Add section 'x' (Referral award) - Required for cross_city_move = true
4. Add section 'y' (Anniversary benefit) - Required for cross_city_move = true

## Cautions
- Always include 'a' (Appointment) even if not explicitly mentioned
- 'e' (Relocation support) is required when support_requested = true, regardless of cross_city_move status
- 'x' and 'y' are required specifically for cross_city_move = true
- Do not include sections not explicitly mandated by policy

Current observations and environment feedback always override this skill.